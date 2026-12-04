# Archived skills

Skills removed from the always-loaded index to keep session context small. Nothing is deleted.

```bash
skills-restore list                    # browse everything, grouped
skills-restore <name> [<name> ...]     # restore specific skills
skills-restore --cluster video-and-remotion
skills-restore --all                   # put everything back
skills-restore --all --source opencode # only the opencode set
```

Restoring a parent also restores any nested skills it contained.

You do not need to restore a skill to use it. `skill-router` indexes the whole
archive and hands back the file path:

```bash
skill-router find "add a stripe checkout" --kind archived
skill-router cluster seo              # everything in one cluster
skill-router clusters                 # all clusters with counts
```

Location: `~/.claude/skills-archive/` and `~/.config/opencode/skills-archive/`  
Manifest: `~/.config/opencode/skills-archive-manifest.json` (240 top-level entries, 2026-10-21)

## 3d-and-motion (18)

- `aframe-webxr` (claude) — Declarative web framework for building browser-based 3D, VR, and AR experiences using HTML and entity-componen
- `animated-component-libraries` (claude) — Pre-built animated React component collections combining Magic UI (150+ TypeScript/Tailwind/Motion components)
- `animejs` (claude) — Versatile JavaScript animation engine for DOM, CSS, SVG, and JavaScript objects. Use when creating timeline-ba
- `babylonjs-engine` (claude) — Comprehensive skill for Babylon.js 3D web rendering engine. Use this skill when building real-time 3D experien
- `barba-js` (claude) — Page transitions library for creating fluid, smooth transitions between website pages. Use this skill when imp
- `blender-web-pipeline` (claude) — Blender to web export workflows for 3D models and animations. Use this skill when exporting Blender models to 
- `lightweight-3d-effects` (claude) — Lightweight 3D effects for decorative elements and micro-interactions using Zdog, Vanta.js, and Vanilla-Tilt.j
- `lottie-animations` (claude) — After Effects animation rendering for web and React applications. Use this skill when implementing Lottie anim
- `motion-design` (claude) — > UI animation and micro-interactions in CSS/JS: duration and easing tokens, hover/press feedback, page and vi
- `motion-framer` (claude) — Modern animation library for React and JavaScript. Create smooth, production-ready animations with motion comp
- `pixijs-2d` (claude) — Fast, lightweight 2D rendering engine for creating interactive graphics, particle effects, and canvas-based ap
- `react-spring-physics` (claude) — Physics-based animation library combining React Spring (spring dynamics, gesture integration, 60fps animations
- `react-three-fiber` (claude) — Build declarative 3D scenes with React Three Fiber (R3F) - a React renderer for Three.js. Use when building in
- `rive-interactive` (claude) — State machine-based vector animation with runtime interactivity and web integration. Use this skill when creat
- `spline-interactive` (claude) — Browser-based 3D design tool with visual editor, animation, and web export. Use this skill when creating 3D sc
- `substance-3d-texturing` (claude) — Comprehensive skill for Adobe Substance 3D Painter texturing and material creation workflow. Use this skill wh
- `threejs-webgl` (claude) — Comprehensive skill for Three.js 3D web development. Use this skill when building interactive 3D scenes, WebGL
- `web3d-integration-patterns` (claude) — Meta-skill for combining Three.js, GSAP ScrollTrigger, React Three Fiber, Motion, and React Spring for complex

## brand-and-design (59)

- `ai-graphic-design` (claude) — Guide for creating logos, brand identities, and visual assets using AI tools — covers tool selection, prompt e
- `algorithmic-art` (opencode) — Use when creating generative or procedural art with code using p5.js, seeded randomness, or parametric design.
- `art-direction` (claude) — "Direct visual and creative work for campaigns, photography, illustration, video, and branded experiences. Use
- `banner-design` (claude) — > Banner graphics for owned channels: website hero/section banner images, email header images, event and confe
- `basic` (claude) — Print-inspired visual language for books, magazines, and reports with editorial grids and expressive typograph
- `bento` (claude) — Modular grid layout with card-like blocks, clear hierarchy, soft spacing, and subtle visual contrast for organ
- `brand-applicator` (claude) — > Apply your personal or company brand to any output Claude produces. Trigger this skill whenever the user say
- `brand-archetype-system` (claude) — "Apply pre-composed aesthetic archetype defaults to jumpstart brand design work covering color, typography, la
- `brand-discovery` (claude) — "Run upstream brand discovery covering audience research, competitive landscape, category dynamics, problem sp
- `brand-guidelines` (claude) — Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit from having 
- `brand-ideation` (claude) — "Generate, evaluate, and narrow brand concepts during early ideation including positioning territories, naming
- `brand-identity` (claude) — "Design or evaluate a brand visual identity system covering logo, color, typography, imagery direction, iconog
- `brand-style-guide` (claude) — "Build or audit a comprehensive brand style guide that documents the full brand system including story, logo s
- `brand-voice` (claude) — "Develop or document a complete brand voice and tone system covering voice attributes, tone shifts by context,
- `branded-carousel-generator` (claude) — Turn source content into a branded social carousel with a consistent visual direction, strong slide-by-slide s
- `brutalism` (claude) — Raw, anti-design aesthetic inspired by concrete architecture with unadorned elements, jarring layouts, and fun
- `canvas-design` (claude) — Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when
- `card-design` (claude) — > Individual card components and card grids: anatomy, grid/masonry/carousel layouts, hover effects, and ready 
- `color-palette` (claude) — > Generate accessible color palettes: OKLCH shade scales (50-950), tinted neutrals, semantic colors, WCAG cont
- `creative-brief` (claude) — "Create or refine a creative brief that bridges discovery and execution. Use this skill whenever the user is s
- `creative-brief-selector` (claude) — "Produce a creative brief grounded in live reference sites and deliberately distinct from existing demos, for 
- `creative-direction` (claude) — "Walk the user through four directional axes (tone register, aesthetic philosophy, audience relationship, sens
- `dark-mode` (claude) — > Dark theme design and implementation for web UIs: surface elevation, desaturated brand colors, text/border t
- `dashboard-design` (claude) — > Data dashboard and admin panel patterns for information-dense interfaces: app shell layout, KPI tiles, chart
- `design-context` (claude) — > Foundational design context skill. Establishes brand identity, color system, typography, design style, and a
- `design-critique` (claude) — > Critique an existing design (web page, HTML/React UI, screenshot, generated image, or Figma frame) with a re
- `design-standards` (claude) — "Apply production-grade design standards when building or reviewing pages, components, or UI. Use this skill w
- `design-system` (claude) — "Build or audit a design system including component library, design tokens, naming conventions, contribution m
- `explainer-graphic` (claude) — Create visual infographics using real-world analogies
- `figma-implement-design` (claude) — Translates Figma designs into production-ready application code with 1:1 visual fidelity. Use when implementin
- `frontend-component-build` (claude) — "Build production-ready frontend components with accessible markup, sensible props, defined states, and tested
- `frontend-design` (claude) — Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps w
- `glassmorphism` (claude) — Frosted glass effect with translucent layers, subtle blur, and luminous borders for depth and modern elegance.
- `graphic-design` (claude) — > Core graphic design skill for one-off visuals via Gemini 3.1 Flash image generation and/or HTML/CSS/SVG code
- `hero-section` (claude) — > Above-the-fold hero section patterns (centered, split, video, minimal typography), background techniques, an
- `icon-design` (claude) — > Design and implement consistent SVG icon systems for UI: keyline grids, stroke rules, optical corrections, o
- `image` (claude) — "When the user wants to create, generate, edit, or optimize images for marketing — blog heroes, social graphic
- `image-generation` (claude) — > Foundational skill for AI-powered image generation using Gemini 3.1 Flash Image Preview. Handles text-to-ima
- `image-treatment` (claude) — > Treat existing images in code: CSS filters, blend modes, duotone, masks and clip-paths, overlays for text le
- `infographic` (claude) — > Standalone infographics that explain data, processes, comparisons, and timelines as a shareable graphic, via
- `landing-page-copy` (claude) — "Write landing page copy with attention to the hero, value proposition, social proof, objection handling, and 
- `landing-page-design` (claude) — > Full, multi-section marketing and conversion pages: section order (hero, social proof, features, how it work
- `layout-composition` (claude) — > Grid systems, visual hierarchy, whitespace, and modern CSS layout patterns (grid, flexbox, bento, container 
- `logo-design` (claude) — "Generate logo variants for a brand, producing multiple production-grade marks across different architectures 
- `material` (claude) — Google's Material Design with layered surfaces, dynamic theming, built-in motion, and responsive cross-platfor
- `mobile-ui-design` (claude) — > Touch-first mobile UI for native-feeling web apps, PWAs, and React Native/Flutter screens: touch targets, bo
- `modern-web-design` (claude) — Modern web design trends, principles, and implementation patterns for 2024-2025. Use this skill when designing
- `playcanvas-engine` (claude) — Lightweight WebGL/WebGPU game engine with entity-component architecture and visual editor integration. Use thi
- `poster-design` (claude) — > Event posters, promotional flyers, and announcement pieces for print or digital display, via Gemini 3.1 Flas
- `presentation-design` (claude) — > Design slide decks as HTML/CSS (custom or reveal.js): slide layouts on a fixed 16:9 canvas, presentation typ
- `product-mockup` (claude) — > Product mockups and showcases: photoreal product/packaging scenes via Gemini 3.1 Flash image editing, and pi
- `professional-graphic-design` (claude) — "Master graphic-design knowledge for producing real visual assets with AI image models — blog and article cove
- `refined` (claude) — Carefully curated, modern minimal style with elegant serif typography and understated, sophisticated palettes.
- `slide-deck-builder` (claude) — Generate visual slide decks with rich components
- `theme-factory` (claude) — Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing page
- `typography` (claude) — > Typography for web and UI: modular type scales, font pairing, heading hierarchy, readable body text, fluid c
- `ui-design` (claude) — > Core UI patterns for components and app screens: tokens, visual hierarchy, interactive states, forms, naviga
- `web-artifacts-builder` (claude) — Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web tech
- `workflow-visualizer` (claude) — Map any system or workflow as a beautiful interactive HTML diagram

## growth-and-experiments (16)

- `ab-testing` (claude) — When the user wants to plan, design, or implement an A/B test or experiment, or build a growth experimentation
- `analytics` (claude) — When the user wants to set up, improve, or audit analytics tracking and measurement. Also use when the user me
- `analytics-strategy` (claude) — "Design measurement frameworks including event taxonomy, KPI hierarchy, dashboard architecture, attribution mo
- `attribution` (claude) — When the user wants to figure out which marketing actually drives conversions and revenue, choose or interpret
- `conversion-tracking` (claude) — Set up, audit, verify, or fix website conversion tracking. Use when the conversion is a form submission, booke
- `cro` (claude) — "When the user wants to optimize, improve, or increase conversions on any marketing page or form — including h
- `cro-optimization` (claude) — "Run conversion rate optimization through hypothesis-driven testing including audit, hypothesis generation, te
- `data-warehouse-experimentation` (claude) — "Running experiments out of the data warehouse instead of via dedicated experiment platforms. SQL-based assign
- `experiment-design` (claude) — "A discipline for designing experiments (A/B tests, multivariate, holdouts) so the results actually answer the
- `experimentation-analytics` (claude) — "How to read experiment results without fooling yourself. Confidence intervals, p-values, multiple testing, se
- `experimentation-platform-orchestrator` (claude) — "A platform decision framework for experimentation. When to use Statsig vs PostHog vs GrowthBook vs Optimizely
- `gsap-scrolltrigger` (claude) — Comprehensive skill for GSAP (GreenSock Animation Platform) and ScrollTrigger plugin. Use this skill when crea
- `locomotive-scroll` (claude) — Comprehensive skill for Locomotive Scroll smooth scrolling library with parallax effects, viewport detection, 
- `product-analytics-setup` (claude) — "How to actually instrument product analytics correctly. Event taxonomy, property design, naming conventions, 
- `revops` (claude) — "When the user wants help with revenue operations, lead lifecycle management, or marketing-to-sales handoff pr
- `scroll-reveal-libraries` (claude) — Simple scroll-triggered reveal animations using AOS (Animate On Scroll). Use this skill when building marketin

## marketing-and-content (85)

- `ai-content-collaboration` (claude) — "How humans and AI compose in content workflows. Where AI legitimately participates, where humans must own, hy
- `beta-program-management` (claude) — "Running closed and open betas that produce real signal. Beta participant selection, structured feedback colle
- `calculator-design` (claude) — "Designing interactive calculators (ROI calculators, pricing estimators, savings projections, mortgage calcula
- `churn-prevention` (claude) — "When the user wants to reduce churn, build cancellation flows, set up save offers, recover failed payments, o
- `co-marketing` (claude) — "When the user wants to find co-marketing partners, plan joint campaigns, or brainstorm partnership opportunit
- `cold-email` (claude) — Write and run B2B cold outbound that gets replies, from cold emails and follow-ups to sending setup, LinkedIn,
- `community-marketing` (claude) — "Build and leverage online communities to drive product growth and brand loyalty. Use when the user wants to c
- `comparison-tool-design` (claude) — "Designing side-by-side comparison tools (plan-compare, product-compare, alternative-compare) that help users 
- `competitor-experience-audit` (claude) — "Audit the brand, UX, and site design of the leading sites in a vertical as a set of observable cross-site pat
- `competitor-profiling` (claude) — "When the user wants to research, profile, or analyze competitors from their URLs. Also use when the user ment
- `competitors` (claude) — "When the user wants to create competitor comparison or alternative pages for SEO and buyer-facing use. Also u
- `content-and-copy` (claude) — "Write or edit website copy, blog content, and editorial pieces with attention to voice, structure, and goal. 
- `content-brief-authoring` (claude) — "How to author a content brief that actually guides a writer (human or AI) to produce a piece that ranks, conv
- `content-distribution` (claude) — "Content distribution as a discipline. Owned channels (newsletter, blog, social), earned channels (PR, syndica
- `content-migration` (claude) — "Move content between platforms, domains, or URL structures while preserving SEO equity, user bookmarks, and i
- `content-planner` (claude) — | Orchestrate comprehensive content research across X, Instagram, YouTube, and TikTok platforms. Runs all rese
- `content-refresh-system` (claude) — "Systematic content refresh discipline. Quarterly audits, refresh prioritization (which pieces, when, how deep
- `content-repurposing` (claude) — "Cross-format content adaptation. Turning one substantial piece into many derivative formats (blog series, ema
- `content-strategy` (claude) — When the user wants to plan a content strategy, decide what content to create, or figure out what topics to co
- `copy-editing` (claude) — "When the user wants to edit, review, or improve existing marketing copy, or refresh outdated content. Also us
- `copywriting` (claude) — When the user wants to write, rewrite, or improve marketing copy for any page, including homepage, landing pag
- `cost-optimization` (claude) — "Audit and reduce infrastructure and tooling costs without sacrificing reliability or velocity. Use this skill
- `customer-research` (claude) — When the user wants to conduct, analyze, or synthesize customer research. Use when the user mentions "customer
- `directory-submissions` (claude) — When the user wants to submit their product to startup, SaaS, AI, agent, MCP, no-code, or review directories f
- `discovery-research-synthesis` (claude) — "Turning research artifacts into actionable PM insight. Customer interviews, user research notes, support tick
- `domain-strategy` (claude) — "Plan, manage, and optimize a domain portfolio. Use this skill for DNS architecture decisions, redirect strate
- `editorial` (claude) — Magazine-inspired editorial layout with refined serif typography, structured grids, and elegant reading experi
- `editorial-qa` (claude) — "Pre-publish QA framework for content. Brief adherence, voice consistency, fact accuracy, structure and clarit
- `email-deliverability` (claude) — "Make sure email actually reaches inboxes. Use this skill when setting up email authentication (SPF, DKIM, DMA
- `email-design` (claude) — > Coded HTML email templates that render across Outlook, Gmail, Apple Mail, and mobile: table layout, fluid-hy
- `email-sequences` (claude) — "Design and write email campaigns and sequences including onboarding flows, lifecycle campaigns, transactional
- `emails` (claude) — When the user wants to create or optimize an email sequence, drip campaign, automated email flow, or lifecycle
- `events` (claude) — "When the user wants to plan, run, sponsor, speak at, or get pipeline from events — webinars, conferences, tra
- `feature-flagging` (claude) — Operational discipline for feature flags as production infrastructure. Flag types, naming, targeting rules, ro
- `feature-launch-playbook` (claude) — "The operational playbook for launching a feature well. Positioning, internal alignment, customer comms, sales
- `form-strategy` (claude) — "Design forms that convert, validate well, resist spam, and integrate cleanly with downstream systems. Use thi
- `free-tools` (claude) — When the user wants to plan, evaluate, or build a free tool for marketing purposes — lead generation, SEO valu
- `influencer-marketing` (claude) — "When the user wants to run influencer, creator, or ambassador partnerships to promote their product — finding
- `information-architecture` (claude) — "Design the structure of a website or product including sitemap, navigation, URL structure, content types, tax
- `instagram-research` (claude) — | Research high-performing Instagram content (posts and reels) from tracked accounts using Apify's Instagram S
- `internationalization` (claude) — "Plan and run a multi-language or multi-region site. Use this skill when adding new locales, choosing URL stru
- `journey-mapping` (claude) — "Build customer journey maps and service blueprints that visualize the end-to-end user experience including to
- `jtbd-framing` (claude) — "The Jobs-to-be-Done framework as applied product methodology. Job statements, struggling moments, hire and fi
- `launch` (claude) — "When the user wants to plan a product launch, feature announcement, or release strategy. Also use when the us
- `launch-runbook` (claude) — "Plan and execute a launch runbook covering pre-launch verification, go-live procedures, DNS cutover, post-lau
- `long-form-content-frameworks` (claude) — "Patterns for individual long-form content pieces. Case studies, whitepapers, research reports, definitive gui
- `market-competitors` (claude) — Competitive-intelligence report from a website or market input. Identifies competitors, analyzes positioning a
- `marketing-copy` (opencode) — Use when writing marketing copy for landing pages, product descriptions, email campaigns, or ad copy.
- `marketing-council` (claude) — "When the user wants multiple expert perspectives on a marketing question — a simulated board of advisors staf
- `marketing-ideas` (claude) — "When the user needs marketing ideas, inspiration, or strategies for their SaaS or software product. Also use 
- `marketing-loops` (claude) — "When the user wants to set up a recurring, self-running marketing workflow — a repeatable loop an AI agent ru
- `marketing-plan` (claude) — When the user needs a comprehensive marketing plan for a client, a company they advise, or their own product. 
- `marketing-psychology` (claude) — "When the user wants to apply psychological principles, mental models, or behavioral science to marketing. Als
- `multi-step-form-design` (claude) — "Designing forms with multiple steps, progress indicators, conditional logic, and save-and-resume mechanics. T
- `offers` (claude) — "When the user wants to design, construct, or improve an offer — the thing they actually sell — including valu
- `okr-design` (claude) — "OKR design as actually shipped, not as conference-talk theory. Outcome statements that drive decisions, key r
- `onboarding` (claude) — When the user wants to optimize post-signup onboarding, user activation, first-run experience, or time-to-valu
- `onboarding-wizard-design` (claude) — "Designing first-run product onboarding wizards that get users to the ah-ha moment without overwhelming them. 
- `oss-contribution-research` (claude) — "Research and prepare an outside contribution to an open-source repo, then stop at a queue item for a human to
- `paywalls` (claude) — When the user wants to create or optimize in-app paywalls, upgrade screens, upsell modals, or feature gates. A
- `people-search` (claude) — > Search, qualify, and enrich people and companies. Use this skill whenever the user wants to find professiona
- `pillar-content-architecture` (claude) — "How to design a content hub that earns topical authority. Pillar topic selection, cluster planning, internal 
- `popups` (claude) — When the user wants to create or optimize popups, modals, overlays, slide-ins, or banners for conversion purpo
- `pricing` (claude) — "When the user wants help with pricing decisions, packaging, or monetization strategy. Also use when the user 
- `product-marketing` (claude) — "When the user wants to create or update their product marketing context document. Also use when the user ment
- `prospecting` (claude) — When the user wants to find, qualify, and build a list of prospects to reach out to, across B2B SaaS, general 
- `public-relations` (claude) — "When the user wants help with public relations, earned media, press coverage, journalist outreach, or media s
- `quiz-and-assessment-design` (claude) — "Designing quizzes, personality assessments, and recommendation tools that segment users into actionable categ
- `referrals` (claude) — "When the user wants to create, optimize, or analyze a referral program, affiliate program, or word-of-mouth s
- `sales-enablement` (claude) — "When the user wants to create sales collateral, pitch decks, one-pagers, objection handling docs, or demo scr
- `signup` (claude) — When the user wants to optimize signup, registration, account creation, or trial activation flows. Also use wh
- `site-architecture` (claude) — When the user wants to plan, map, or restructure their website's page hierarchy, navigation, URL structure, or
- `sms` (claude) — When the user wants to plan, build, or optimize SMS, MMS, or WhatsApp marketing — including welcome flows, aba
- `social` (claude) — "When the user wants help creating, scheduling, or optimizing social media content for LinkedIn, Twitter/X, In
- `social-media-graphic` (claude) — > Organic social media graphics (posts, stories, carousels, profile headers/covers) sized for Instagram, X/Twi
- `stakeholder-communication` (claude) — "Communicate effectively with stakeholders across functions and seniority levels. Use this skill when writing 
- `team-onboarding-playbook` (claude) — Design a structured onboarding experience that gets new team members productive in 30, 60, and 90 days. Use wh
- `tiktok-research` (claude) — | Research high-performing TikTok videos from tracked accounts using Apify's TikTok Scraper. Identifies outlie
- `upgrade-flow-design` (claude) — "Designing free-to-paid conversion flows for SaaS products. Trigger moments, paywall design, value demonstrati
- `usability-testing` (claude) — "Plan and run usability tests on existing or prototype designs including test design, task scripts, moderation
- `user-feedback-aggregation` (claude) — "Collecting and synthesizing user feedback across channels (support tickets, NPS, in-app feedback, sales calls
- `ux-research` (claude) — "Plan and execute user research including research planning, recruiting, interview design, qualitative synthes
- `vendor-evaluation` (claude) — "Evaluate, select, and contract with vendors and SaaS tools. Use this skill when comparing alternatives, runni
- `x-research` (claude) — | Research high-performing X/Twitter content from tracked accounts using Apify's Tweet Scraper V2. Identifies 
- `youtube-research` (claude) — | Research high-performing YouTube videos in a niche using TubeLab's outlier detection API. Identifies outlier

## paid-ads (8)

- `ad-creative` (claude) — "When the user wants to generate, iterate, or scale ad creative — headlines, descriptions, primary text, or fu
- `ad-creative-design` (claude) — > Paid advertising creative: IAB display banners (300x250, 728x90, etc.), Google Display and Performance Max a
- `ads` (claude) — "When the user wants help with paid advertising campaigns on Google Ads, Meta (Facebook/Instagram), LinkedIn, 
- `ads-creative-development` (claude) — "How to produce ad creative that converts at performance scale. Hook patterns, format selection, video pacing,
- `ads-performance-analytics` (claude) — "How to read paid media dashboards without fooling yourself. Attribution models, platform reporting quirks, mu
- `lead-magnet-design` (claude) — "Designing lead magnets that earn the email. The discipline of building gated content (ebooks, templates, chec
- `lead-magnets` (claude) — When the user wants to create, plan, or optimize a lead magnet for email capture or lead generation. Also use 
- `paid-media-strategy` (claude) — "A discipline for running paid media that does not light money on fire. Hypothesis writing for paid spend, cha

## seo (18)

- `ai-seo` (claude) — "When the user wants to optimize content for AI search engines, get cited by LLMs, or appear in AI-generated a
- `programmatic-seo` (claude) — When the user wants to create SEO-driven pages at scale using templates and data. Also use when the user menti
- `schema` (claude) — When the user wants to add, fix, or optimize schema markup and structured data on their site. Also use when th
- `seo-aeo-geo` (claude) — "Optimize content and site structure for AI-driven search experiences including AI overviews, large language m
- `seo-audit` (claude) — When the user wants to audit, review, or diagnose SEO issues on their site. Also use when the user mentions "S
- `seo-audit-orchestration` (claude) — "Master orchestrator for a full SEO audit suite powered by the Ahrefs MCP. Use this skill when running a compr
- `seo-backlink-audit` (claude) — "Audit a backlink profile using Ahrefs MCP data: profile health, anchor text distribution, toxic link identifi
- `seo-competitor` (claude) — "Run a competitive SEO analysis comparing the user's site to chosen competitors across SERP overlap, content d
- `seo-content-audit` (claude) — "Audit existing content across a site to decide what to keep, update, merge, redirect, or delete. Use this ski
- `seo-content-gap-audit` (claude) — "Audit content gaps and decay using Ahrefs MCP data: missing topics, thin coverage, outdated content, and deca
- `seo-keyword` (claude) — "Run keyword research, classify by search intent, cluster into topical groups, and prioritize for content prod
- `seo-keyword-gap-audit` (claude) — "Find keywords competitors rank for that the target property does not, and prioritize them by opportunity. Use
- `seo-offpage` (claude) — "Plan and execute off-page SEO including link building, digital PR, brand mentions, citation building, and ext
- `seo-onpage` (claude) — "Run a comprehensive on-page SEO audit or optimization pass covering title tags, meta descriptions, header str
- `seo-rank-tracking` (claude) — "Set up and run rank tracking using Ahrefs MCP: pick the right keywords to track, segment them by purpose, set
- `seo-site-health-audit` (claude) — "Triage technical SEO findings from Ahrefs Site Audit (and similar crawlers) by SEO impact, not just severity.
- `seo-technical` (claude) — "Run a comprehensive technical SEO audit covering crawlability, indexability, rendering, site architecture, st
- `seo-traffic-diagnosis` (claude) — "Diagnose organic traffic changes (drops, stalls, or unexpected wins) using Ahrefs MCP plus Search Console dat

## vertical-and-misc (24)

- `accessibility-audit` (claude) — "Run a comprehensive WCAG accessibility audit covering perceivable, operable, understandable, and robust princ
- `algolia-search` (opencode) — "Use when implementing or tuning Algolia search — record and index design, splitting large records, searchable
- `aso` (claude) — "When the user wants to audit or optimize an App Store or Google Play listing. Also use when the user mentions
- `burpsuite-analysis` (opencode) — Use when analyzing Burp Suite scan results to extract findings, categorize vulnerabilities, and generate secur
- `chatbot-flow-design` (claude) — "Designing conversational flows for website chatbots and AI agents. Intent recognition architecture, branching
- `contract-reviewer` (claude) — Review any contract and flag what matters before you sign. Use this skill when the user says "review this cont
- `event-sourcing` (opencode) — Use when implementing event sourcing, CQRS, or rebuilding state from an append-only event log.
- `evidence-based-reviews` (claude) — "Produce honest product reviews and buying guides without fabricated first-hand experience, using disclosed ev
- `funnel-flow-architecture` (claude) — "Architecting cross-tool conversion flows that match audience and stage. Landing page to lead magnet to nurtur
- `hf-cli` (opencode) — Use when uploading, downloading, or managing models and datasets on the Hugging Face Hub via the CLI.
- `humanizer-repo` (claude)
- `humanizer-venv` (claude)
- `integration-orchestrator` (claude) — "Generate a phased delivery orchestration plan for creative-direction-driven work: which skills run when, what
- `interactive-product-tour` (claude) — "Designing in-product tours, tooltips, and contextual help that teach product capabilities without becoming fr
- `lessie-email` (claude) — > Send, manage, and automate emails across multiple providers (Gmail, Outlook, Official Email) via MCP. Use th
- `link-building` (claude) — "When the user wants to earn backlinks or third-party mentions that lift rankings and AI citations. Also use w
- `media-asset-management` (claude) — "Plan and run a media pipeline for images, video, and downloadable assets. Use this skill when designing image
- `openrig-skills` (claude) — "Use when an agent running inside OpenRig needs the right skill or context for fleet recovery, seat handover, 
- `product-configurator-design` (claude) — "Designing build-your-own product configurators (Tesla-style, custom-pricing, plan-builders) with constraint l
- `refocusing` (claude) — >- Use when a long-running agent may have lost the product outcome, when context was compacted, when work has 
- `rigs` (claude) — Use when a person in their own Claude Code or Codex session mentions OpenRig, rigs or the rig command, or want
- `scheduler-and-booking-design` (claude) — "Designing meeting schedulers and booking experiences that qualify leads, set up calls well, and convert at hi
- `smart-contract-security` (opencode) — Use when auditing smart contracts for vulnerabilities like reentrancy, overflow, or access control issues usin
- `vertical-site-conventions` (claude) — "Compose pages and sites that read as their vertical: ecommerce-catalog storefronts that look like storefronts

## video-and-remotion (12)

- `remotion-best-practices` (claude) — Router for all Remotion skills
- `remotion-captions` (claude) — Transcribing, displaying and animating captions
- `remotion-create` (claude) — Create a new Remotion video
- `remotion-docs` (claude) — Search Remotion documentation
- `remotion-interactivity` (claude) — Structure Remotion markup for interactivity
- `remotion-maps` (claude) — Remotion Map animation knowledge
- `remotion-markup` (claude) — Content, animation and effects best practices
- `remotion-multimedia` (claude) — Interacting with Mediabunny
- `remotion-render` (claude) — Export a Remotion video
- `remotion-saas` (claude) — Build an app with Remotion
- `remotion-studio` (claude) — Preview a Remotion video
- `remotion-upgrade` (claude) — Upgrade Remotion, and related packages
