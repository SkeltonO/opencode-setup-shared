import { Plugin } from "@opencode/plugin"
import { execFile } from "node:child_process"
import { promisify } from "node:util"

const exec = promisify(execFile)

const SCRIPT = "/Users/osamazassir/.local/bin/context-check"
const TTL_MS = 5 * 60 * 1000
const TIMEOUT_MS = 10_000

interface Problem {
  severity: string
  check: string
  detail: string
  file?: string
  fix?: string
}

interface Report {
  problems?: Problem[]
  ok?: boolean
}

// The context hook runs before every model call. Cache so the check costs one
// process spawn per location per TTL window, not one per request.
let cache: { at: number; dir: string; report: Report | null } = {
  at: 0,
  dir: "",
  report: null,
}

async function check(dir: string): Promise<Report | null> {
  if (cache.dir === dir && Date.now() - cache.at < TTL_MS) return cache.report

  let report: Report | null = null
  try {
    const { stdout } = await exec(SCRIPT, ["--dir", dir, "--json"], {
      timeout: TIMEOUT_MS,
      maxBuffer: 1 << 20,
    })
    report = JSON.parse(stdout)
  } catch (error) {
    // The script exits 1 when it finds problems and still prints JSON to stdout,
    // so a non-zero exit is a normal result rather than a failure.
    const stdout = (error as { stdout?: string }).stdout
    if (stdout) {
      try {
        report = JSON.parse(stdout)
      } catch {
        report = null
      }
    }
  }

  cache = { at: Date.now(), dir, report }
  return report
}

export default Plugin.define({
  id: "context-check",
  async setup(ctx) {
    await ctx.session.hook("context", async (event) => {
      const dir = ctx.location.directory
      const report = await check(dir)
      const problems = report?.problems ?? []
      if (problems.length === 0) return

      const lines = problems.map((p) => {
        const where = p.file ? ` in ${p.file}` : ""
        const fix = p.fix ? ` Fix: ${p.fix}` : ""
        return `- [${p.severity}] ${p.check}${where}: ${p.detail}.${fix}`
      })

      event.system.push({
        type: "text",
        text: [
          "Starting-context regression detected by context-check:",
          ...lines,
          "Report this to the user. Do not edit the flagged files or re-baseline unless they ask.",
        ].join("\n"),
      })
    })
  },
})
