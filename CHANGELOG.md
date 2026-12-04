# Changelog

- Seat-kit reviewer verification derives a narrowly scoped final-QA source identity
  from the active sealed workflow and complete immutable packet. Same-SHA delivery
  refs are reported as aliases only for the exact combined revision, while the
  ticket-bound source ref, its remote tip, main-reachability fence, and ordinary
  source verification remain strict.

All notable changes to Pursers are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Add optional exact worker model routing by ticket tier, preserving legacy dispatch when no rule is configured. Persisted offers and claims enforce the same rule, policy updates preserve omitted fields, and fleet demand starts only matching worker inventory while reporting unsupported model capacity. A deliberately explicit fresh-board onboarding intent lets an unbound writer/coordinator become first admin without changing coordinator seat capabilities. See [adding agents](docs/guides/adding-agents.md).

### Fixed

- Managed Goose turns request the installed worker or reviewer skill for their role. Set `enable_role_skills` to `false` to omit this instruction.

- Temp-root cleanup ignores its own quarantine verification descriptor while preserving roots held open by another handle or process.

- Preserve validated workflow and recovery metadata when reading or extending an existing project registry, so dispatch-policy maintenance and new Sonar project onboarding remain compatible with existing workflows.

- Make CI fixtures independent of operator Git identity and host interpreter site-packages, regenerate the Python 3.12 CLI reference, and give the one-second Central dispatch-deadline regression test a bounded allowance for loaded event loops without changing runtime timing.
- Remove an obsolete VM-fork notice from the upstream README.

### Added

- Add a portable `pursers-install` skill and deterministic plan/apply/doctor
  helper for a new private installation using `pursers==5.2.1`. The helper
  preserves existing roots, records resumable progress without credential
  contents, and reports service, board, and Fleet/harness readiness separately;
  service activation and host/MCP configuration remain deferred.
- Add finite read-only AG-UI 1.0 capability and SSE observation routes backed
  only by already-loaded bounded Fleet detail caches. Mutation, run, resume,
  and live journal streaming remain unavailable or deferred.
- Refresh Fleet Projects around work, current stage, next action, publication,
  final QA, and security evidence. Integration alone is never reported as ready
  for team merge; missing facts and bounded coverage remain unknown.
- Add an optional finite AG-UI observation consumer on the existing dashboard
  refresh cadence, with abortable project scopes and fallback to the loaded Fleet
  snapshot. A failed Central snapshot now shows connection recovery guidance
  instead of first-project setup.
- Fleet Projects now follows active Fleet-enabled project registry entries rather
  than readable board discovery. Shared-board projects retain separate cards and
  correct removal targets; shared work totals count once. Unregistered test boards
  no longer appear as projects, and unavailable registry/summary data is explicit.
- Fleet's detail event refresh now explicitly disables catchup activity touches
  and cursor acknowledgements, so an admitted stale dashboard identity can read
  without being reactivated or changing lease/member activity state.

### Fixed — bounded customer PR summaries and restart-safe draft reconciliation

- Render ready, draft, and rolling-update descriptions within 3,700 UTF-16 code units.
  Full member evidence and QA reports remain untruncated in the private delivery ledger
  and canonical QA packet; the PR summary uses immutable source-manifest digests and
  explicit pending-QA/security and manual-merge boundaries. Preflight the exact body
  before snapshot or PR mutation reservations.
- Let sealed-workflow preparation reach read-only reconciliation for an existing
  report-held draft intent without retrying its create. Persist the derived
  `draft_open` state after confirmed reconciliation so it survives restart.

### Added — opt-in report-held draft delivery

- Preserve strict final-QA delivery as the default while allowing a board-admin
  controlled per-project `final_validation_delivery: "draft_with_report"` option.
  A verified completed independent QA review may publish one correlated ADO draft
  PR with its exact report and explicit pending QA/security status. It never
  approves QA, clears VA/RA holds, promotes a PR to ready, merges, or deploys.
  See [project workflow delivery](docs/butler-project-workflows.md).

### Fixed — final-QA workspace branch binding

- Bind activated final-validation workspaces to a deterministic ticket branch at
  the immutable combined source SHA. Authorized workers may safely attach clean
  exact-SHA detached legacy worktrees and fast-forward only an unused deterministic
  branch proven ancestral to that SHA using compare-and-swap. Read-only recovery
  reports detached state and branch recoverability truthfully; ordinary workers,
  reviewers, dirty/foreign/ambiguous workspaces, and divergent or elsewhere-attached
  branches remain fail-closed. See the [project workflow guide](docs/butler-project-workflows.md).

### Fixed — reviewer workspace recovery

- Allow an independently assigned reviewer with the exact live submitted-ticket review lease to ask an idempotent bounded coordinator information question using unchanged read/review scopes. Reject expired, foreign, cross-ticket, and unrelated question attempts.
- Keep event runners alive and leases recoverable when exact submitted candidate identity is missing or context-question reporting fails: sanitize and durably report the typed blocker, avoid paid model launch, and use canonical human-hold/release APIs. Legacy candidates without branch and full SHA require owner/Butler republishing; reviewers never guess a commit.
- Add regression coverage for least-privilege question authorization, runner hold/release recovery, and the claim-release client call. See [reviewer event recovery](docs/operations/event-recovery-context.md).

### Added — private Sonar–ADO source fork

- Ground both technical holds and coordinator questions in verified existing
  ticket-workspace facts and bounded same-workflow source references, including
  independently accepted closed foundations and test harnesses. Hydrate oversized
  list references before routing so large tickets remain visible to supervision.
  The autonomous project-sweep deadline now defaults to 120 seconds when omitted;
  explicit project overrides and existing storage limits remain unchanged.
- Add project-bound autonomous technical recovery with explicit operator activation,
  a resident timer independent of board events, paged backlog supervision, per-project
  deadlines and fair scheduling. Durable decision reservations, retry backoff and
  no-progress budgets prevent repeated model calls for unchanged blockers. Business
  contracts, scope expansion, independent review and final combined QA retain their
  existing authority boundaries. See [the recovery configuration guide](docs/butler-technical-recovery.md).
- Supply event runners with verified project, Git repository and preserved ticket
  workspace context while keeping the process in its own identity directory.
  Recovery preserves existing work and validates current authorization before
  provisioning a workspace or starting a paid model turn.
- Reconcile historical inactive work ownership through Central's canonical lifecycle
  rules while preserving genuine or ambiguous work and review leases. Clarify worker
  continuation and reviewer comparison against unchanged baseline findings; scoped
  acceptance does not waive final application validation.
- Add explicitly activated project workflows to the resident Butler. Coordinator
  and managed-source tickets share guarded dependency release, independent
  member acceptance, combined-source QA and configured batch PR or branch-only
  delivery. Configuration pins the sealed cohort and effective delivery policy
  to the registered project, board, repository and protected fleet clone.
  See the [project workflow guide](docs/butler-project-workflows.md).
- Add a reviewed-cohort delivery adapter around the existing batch runtime.
  Prepare the owned combined branch without publication, then require independent
  QA bound to its exact source, complete membership and policy before release.
  Retain durable correlation and unknown-outcome reconciliation. Native workflow
  wiring and explicit project activation are separate prerequisites.
- Record bounded, redacted event-runner diagnostics in private files and expose
  typed outcomes. A successful child exit does not establish ticket completion;
  lease, drain and bounded continuation rules remain in force.
- Clarify the VM role contract: resident Butler owns both intake routes through
  dependency progression, scoped review, combined QA and configured integration/
  PR delivery. Coordinator supplies requirements and genuine domain answers.
  Record the implementation/activation plan separately from skill installation.
- Add separate VM coordinator and Butler skills for the human-requirement and
  resident-automation workflows. Document identity and question ownership,
  source grouping, effective tier/capacity/delivery policy, progressive reads,
  installation and rollback. Keep these VM skills separate from the portable
  bundle and from the resident daemon's paid model prompts.

### Fixed — private Sonar–ADO source fork

- Bind native reconciliation and source-writeback ownership to the registry
  actually read by the resident. Carry original source issue IDs into QA
  evidence and persist confirmed delivery receipts in the intake index, with
  recovery after an index-save failure or restart and protection for unknown
  remote outcomes.
- Preserve accepted scoped-validation evidence when a member discloses unrelated
  baseline failures. Keep combined validation and independent final QA as
  separate delivery gates; retain the original failure reports.
- Frame final-QA metadata for the installed MCP SDK and bind approval to the
  actual immutable Central submission and independent-review records using a
  digest of the complete prepared delivery identity.
- Allow a batch PR's exact mapped base and customer target to be the same branch.
  The owned integration and snapshot refs remain separate; no customer final
  merge or environment-branch write is authorized by this setting.
- Default direct Central and IDE bulk reads to summary pages, with opaque
  continuation cursors and explicit routes to full ticket details and retained
  history. Preserve summary history counts, internal SDK work views, stored
  ticket text and the expanded board-state capacity. Expose history paging in
  worker/reviewer relay profiles and bound both question-provider protocols
  before paid I/O without escaping Unicode inside the model's prompt text.
- Recover byte-capped ticket projections through bounded, watermark-checked work
  pages and same-reader detail hydration. Preserve explicit incomplete fences
  through fleet inventory and return a blocked result before fleet effects or
  paid intake decisions; protect exact and unknown `creating_report` holders.
- Page and hydrate approval audit inputs, resolve each ticket's registered
  repository and pinned branch revision, and invalidate stale classifications
  after failed refreshes.
- Make agent-facing MCP bulk reads progressive by default: ten summary tickets
  per list page and a ten-item, 16-KiB board snapshot. Explicit view/size requests
  remain available; internal control-plane reads retain their complete evidence.

- Restore regression tests paired with the VM's installed stale-seat recovery,
  including bounded retries across executor restarts and cross-board lease
  protection. Update the observer fixture to name its SQL columns after the
  reactivation counter was added to the executor schema.
- Permit macOS ACP runners to traverse intermediate executable symlinks using
  metadata-only permissions. Virtualenv startup and local Git commits remain
  inside the sandbox; operator configuration and unrelated sibling files remain
  unreadable.
- Rebuild the private component lock from the imported Central and Client
  sources with the pinned build toolchain. Artifact-drift checks remain enabled;
  package versions and upstream published artifacts are unchanged.

## [5.2.1] - 2026-10-05

This release includes `pursers-central==0.1.8`,
`pursers-client==0.1.9`, `pursers-personal-import==5.0.0`,
`pursers-personal==5.2.1`, `pursers==5.2.1`,
`pursers-wait-bridge==0.1.7`, and
`pursers-acp==0.1.9`.

Upgrade `pursers`, Personal, and ACP together and follow the
[5.2.1 patch upgrade guide](docs/releases/UPGRADE-v5.2.1.md). Central, Client,
Personal Import, and Wait Bridge are unchanged and retain their published
versions and artifact bytes.

### Fixed

- Prevent Fleet cold loads from overflowing Python's five-connection default
  listen queue while Chromium fetches the shell and route modules. The
  dashboard listener now admits a bounded 64 queued connections and 32 active
  request threads. Requests beyond the active limit are refused without
  blocking the accept loop, so shutdown remains responsive under saturation;
  actual-listener burst and saturation tests plus 12 uncached Chromium
  Settings reloads verify every required script and stylesheet arrives.
- Reflow the populated Fleet Automation policy card at 200% browser zoom when
  a platform scrollbar reduces the available CSS width. Container-driven
  command stacking and bounded intrinsic tracks keep the title, state,
  configured fields, connector details, and all actions inside the page
  without hiding horizontal overflow.
- Strengthen the hermetic Settings browser gate with a realistic configured
  automation policy, ten synthetic approved-template identifiers, connector
  state, scrollbar-equivalent narrow width, and direct geometry checks for the
  policy card and its nested content in light/dark and Simple/Advanced modes.
  The original 24-case layout and interaction gate remains intact.

## [5.2.0] - 2026-10-05

This release includes `pursers-central==0.1.8`,
`pursers-client==0.1.9`, `pursers-personal-import==5.0.0`,
`pursers-personal==5.2.0`, `pursers==5.2.0`,
`pursers-wait-bridge==0.1.7`, and
`pursers-acp==0.1.8`.

Upgrade Central, clients, Personal, the wait bridge, managed runners, and ACP
as one compatible cohort. Preserve live leases and positive cursors, and follow
the [5.2.0 upgrade and configuration guide](docs/releases/UPGRADE-v5.2.0.md).

The release includes the independently reviewed Settings layout fix and a
required Chromium layout and interaction gate. Release candidates must pass
the full strict CI and browser gate before tagging or publication.

### Added

- Add a guarded Fleet setup flow for native Codex/Goose and exact-version ACP
  Registry runners. Catalog refresh is read-only; plan/apply shows the pinned
  distribution, bounded install, account isolation, session options, managed
  template, and lease-aware activation before changing state. Binary archives
  require SHA-256 and reject traversal, links, special files, and oversized
  extraction. Existing native presets remain valid and are never migrated
  automatically. Provider-authenticated ACP activation stays fail-closed until
  a dedicated auth/egress boundary is configured; Zed remains an optional GUI
  client rather than a dependency of headless seats.
- Complete the non-Settings Nocturne workflow routes with an `#/inbox` entry
  point (while preserving `#/approvals`), evidence-first ticket detail, bounded
  submission/test/file evidence, independent review rounds, coordination
  questions, worker-assessment provenance, a desktop lifecycle Kanban with an
  intentional mobile list, and a typed Inbox master/detail flow with independent
  actionable/history bounds and source-specific guarded actions.
- Introduce the first Nocturne Fleet Dashboard slice: a light/dark token system,
  accessible mobile navigation drawer, source-backed Home status and observed
  seat summaries, and project-scoped intent entry without changing dashboard
  authorization or runtime behavior.
- Add a versioned, secret-safe managed configuration contract and complete
  Settings workspace for Fleet operators. Typed editors now cover source
  connectors and onboarding, delivery, seats and dispatch, membership, board
  policy, Central retention, Butler and diagnostics; immutable plans retain
  admin/stale-state checks, exact read-back, rollback evidence, secret
  redaction and explicit restart semantics.
- Apply the supplied Pursers artwork to the repository README and Fleet
  Dashboard navigation, with normalized tracked assets, byte-fidelity records,
  responsive intrinsic sizing, and an explicit safe binary PNG route.

### Fixed

- Keep the Fleet Settings toolbar, section navigation, and editors in a dedicated
  full-width page flow instead of the reusable card grid. Container-aware
  wrapping now prevents control overlap across narrow, desktop, and zoomed
  layouts, backed by a required hermetic Chromium geometry and interaction gate.
- Update the dashboard MCP client to 2.2.0, MCP Apps to 2.0.3, Zod to
  4.6.5, and Vite to 8.3.2. CI now builds the dashboard bundle as well as
  checking its types so dependency updates exercise the bundler.
- Clear a failed wait-bridge connection even when transport teardown raises
  or is cancelled, so the next call can join with a fresh client instead of
  reusing the closed transport. Teardown errors remain visible to callers.
- Preserve active seat turns across transient HTTP timeouts whose exception
  chains reach the underlying transport library. Bounded recovery now recognizes
  those typed causes while mixed authorization or validation failures still stop.

- Keep idle Butler refreshes from repeatedly rewriting unchanged observation
  and Fleet state. Observer freshness remains bounded by a five-minute durable
  heartbeat, while Central now returns exact coordinator state duplicates
  without copying and encoding the complete board document, while preserving
  the board generation fence and value preconditions.
- Preserve the exact Central and board identity when changing Fleet Settings
  scope in browser-parsed HTML, including duplicate board names across Centrals,
  and cancel any pending plan when that scope changes.
- Reconnect a persistent wait-bridge process after transient Central transport
  failures instead of reusing the failed MCP session on every re-arm. Cursors
  remain unchanged, authentication/configuration failures remain fail-closed,
  and three-board push waits recover without enabling polling. Butler registry
  refreshes now reuse their bounded coordinator snapshot, removing the duplicate
  1,000-item/750-KiB snapshot and ticket-list pass per active board.
- Apply saved ACP `configOptions` selections after session creation and before
  the first prompt, failing closed when a model, mode, or reasoning choice is no
  longer advertised.

- Preserve advanced managed-seat scope, credential-reference, Personal command,
  and connector names during partial dashboard edits. Seat plans now expose a
  stable typed contract, revision-bound provenance, restart semantics, and
  effective-state read-back while rejecting stale or unknown fields.
- Classify coordinator/orchestrator `a2a_wait(wait_for="auto")` failures as
  pre-subscription configuration errors instead of transport outages, preserve
  the caller cursor for an explicit re-arm, and keep them out of reconnect and
  push-failure accounting. Orchestrator digests now mark disconnected or
  cursor-behind cached views as stale with exact per-board cursor gaps.
- Keep event seats and the resident Butler alive through bounded, typed recovery
  of nested transient transport groups. Recovery preserves positive cursors,
  pending events, leases and active model processes; mixed/authentication groups
  fail closed, and exhaustion records a durable actionable reason without a
  duplicate model launch. A failed Butler registry refresh skips to the next
  scheduled cycle rather than immediately replaying potentially completed
  mechanical actions.
- Recover a verified crashed managed seat as a new executor incarnation without
  replaying an old successful start. Duplicate observations use a generation and
  process-reference CAS; live leases and unverified identities fail closed. A
  signed, lease-safe `adopt` action records verified operator-started processes
  without silently accepting an arbitrary replacement PID.
- Honor executor failure backoff before restarting a recovered seat, and keep
  signed operation replay stable when authentication timestamps and deadlines are
  renewed. Cooldown rejections can retry within the bounded controller policy;
  committed, uncertain and changed-business-payload operations remain fail-closed.
- Keep event-seat drivers alive after bounded model timeout/failure, skip stale or
  foreign journal work before model launch, and retain the existing one-shot owned
  continuation and human-escalation contract.
- Recover a drained seat's signed stop once after an exhausted pre-execution
  `live_lease` rejection and a fresh lease-free observation, without replaying
  committed or uncertain outcomes. Managed event seats now advertise no new work
  while draining, finish an owned lease, and clear the drain marker only on an
  explicit signed restart.

## [5.1.0] - 2026-10-03

This release includes `pursers-central==0.1.7`,
`pursers-client==0.1.8`, `pursers-personal-import==5.0.0`,
`pursers-personal==5.1.0`, `pursers==5.1.0`,
`pursers-wait-bridge==0.1.6`, and
`pursers-acp==0.1.7`.

Upgrade Central, clients, the wait bridge, managed runners, and ACP as one
compatible cohort. A package upgrade does not migrate or restart running
services. Back up Central and fleet state, preserve cursors and live leases,
and follow the [5.1.0 upgrade and configuration guide](docs/releases/UPGRADE-v5.1.0.md).

### Added

- Supported macOS Codex CLI autoscaling through the existing signed Fleet
  Executor and registry reconciler: event-driven subscription seats make no idle
  model call, local profile/auth readiness remains distinct from unknown remote
  quota, disabled seats stay inventory-only, host headroom is operator-configured,
  and a fail-closed preview/confirm handoff audits legacy controller processes,
  duplicates and live leases without performing the operator's cutover.

- Opaque, integrity-protected, principal- and filter-bound keyset pagination for
  ticket lists, with explicit live-read consistency, response byte bounds,
  lazy archive hydration, retained-history pages, compatible client traversal,
  and bounded Fleet Work controls. Existing cursor-free reads remain valid.

- Add an additive version-1 ticket `activity` projection across intake, queue,
  work, validation, independent review, integration, delivery, and configured
  completion. Fleet now shows the authoritative attempt, actor, meaningful-update
  freshness, blocker, next action, bounded evidence references, and optional
  worker estimate without treating lease keepalive as progress. Delivery notices
  preserve whether the supported boundary is a pull request or integration.

- A small versioned MCP help index with lazy role, workflow, authorized board,
  and ticket resources, plus host-neutral role-aware prompts. The Zed relay keeps
  legacy prompt/resource discovery, rechecks board authorization on every dynamic
  read, and reports unavailable digest engines explicitly instead of presenting a
  fake empty board.

- Optional board-scoped agent display names with compare-and-set updates,
  reset-to-operational-name behavior, bounded audit history, and Team UI editing.
  Display labels survive Central restarts and credential refresh while stable
  `agent_id`, `agent_name`, principal, roles, leases, and historical actor
  evidence remain unchanged. Older clients continue to use `agent_name`.

- A versioned portable `pursers-start`, `pursers-work`, `pursers-review`, and
  `pursers-operate` Agent Skills bundle, with progressive role references and a
  dry-run-first project or user installer for Zed, Codex, and goose. Conflicts
  are preserved explicitly, repeat installs are idempotent, exact copies can be
  removed safely, and the skills never configure credentials or expand roles.

- Configurable delivery policy inheritance across global defaults, explicit named
  groups, and repository overrides, with field provenance, presets, reset-to-inherit,
  guarded activation and draft-only visibility for runtime capabilities that are not
  installed yet. Existing delivery routes and in-flight PRs remain unchanged until
  an operator activates a supported repository policy.
- Explicit revision-bound activation for resident `batch_pr` and `branch_only`
  delivery, preserved across registry reload/admin/doctor paths. Ready cohorts can
  collect independently reviewed commits into one frozen or rolling customer handoff;
  stale drafts and unsupported resident triggers remain inert and fail closed.

- Guided per-repository delivery settings in Projects, linked from Settings. Create
  a dedicated delivery branch from the exact mapped base, preserve source mappings,
  and configure defaults for future onboarding with guarded preview and CAS apply.
- Deterministic, exact-SHA integration of approved ticket PRs into the configured
  delivery branch, with durable completion attempts and truthful Work/ticket status.
  The mapped base and environment branches remain human-owned; unavailable connector
  validation blocks integration. See [delivery setup](docs/integration-delivery.md).

### Fixed

- Preserve the Board Butler batch engine's durable `in_delivery` state while
  projecting boundary-specific `pr_created` or `integration_merged` activity.
  Legacy per-ticket PR records keep their existing `pr_*` storage contract.

- Fleet Home cold opens now return bounded per-board summaries before optional
  ticket, event, handoff, and human-request enrichment. Slow boards remain
  visibly pending instead of contributing false zeroes, the browser coalesces
  refreshes, and expired full results are labelled stale while one background
  refresh runs. Registry discovery is also bounded: a slow first discovery
  returns the known home board as an explicit lower-bound view, while an empty
  timed-out browser request retries after one second instead of five.

- Fleet dashboard board navigation now paints the already-loaded bounded summary
  immediately, coalesces each route's reads, cancels stale route work, backs off
  while hidden or disconnected, and skips unchanged DOM renders. Optional overhead
  metrics no longer delay useful Team/Home data; read-only Central calls can overlap
  while mutation calls retain their serialization boundary.

- Add explicit `test_output` to Central and client submission tools and
  `--test-output` / `--test-output-file` to generated worker helpers. Preserve
  bounded, scrubbed evidence in submission history; accept legacy
  `Required test_output:` notes. Missing required evidence on verified code
  submissions now preserves the claim and returns a corrective error before
  review dispatch, preventing avoidable rejection loops.

- Correct Codex event-seat provisioning and migration fixtures so the signed
  Fleet Executor keeps its isolated Python runtime, preserves `CODEX_HOME`,
  and validates the complete executor dependency set before a controller
  handoff.

## [5.0.9] - 2026-10-01

This release includes `pursers-central==0.1.6`,
`pursers-client==0.1.7`, `pursers-personal-import==5.0.0`,
`pursers-personal==5.0.9`, `pursers==5.0.9`,
`pursers-wait-bridge==0.1.5`, and
`pursers-acp==0.1.6`.

This release brings managed Sonar intake, grouped repair tasks, capacity-aware
dispatch, and verified Azure DevOps PR delivery into one automated workflow.
It also fixes unfinished model turns that could leave work or review leases
held indefinitely while an idle runner appeared busy.

Upgrade Central, client, and managed runners together. Regenerate existing seat
helpers so passive waits use keepalive renewal, retain cursors and intake indexes,
and preserve in-flight branches and evidence. Source intake and local fleet
execution remain opt-in; upgrading does not add providers or start extra seats.
See the [configuration and migration guide](docs/managed-intake.md).

- Recover unfinished event-seat work/review leases with a durable bounded
  continuation instead of waiting forever after a model exits. Exhausted recovery
  surfaces human input and releases the lease; exact review holders can request
  that pause. Passive joins now report keepalive rather than model progress.

- Track fleet idle grace independently for workers, reviewers and ACP workers,
  so demand in one role does not keep unrelated idle seats running.

- Attribute fleet lease protection to the work/review holder while preserving unknown-holder guards.
  Reject event runner repository boundaries that exclude active registry clones before model calls.

- Scale the shared local fleet from active registry project demand, counting separately
  managed projects once. Accept complete coordination scans when ticket payloads
  are truncated, so larger boards do not incorrectly disable eligible fleet seats.
  Use Linux available memory, including reclaimable cache, for host headroom.

- Retry Central intake quota refusals after backoff instead of tripping the permanent
  creation breaker. Allow explicit null/none hourly creation limits independently
  of concurrent seat caps, preserving existing defaults and authorization.

- Release grouped-intake file holds after confirmed PR delivery while retaining
  issue deduplication and active/uncertain-delivery holds. Let Butler plan a ready
  queue from fresh fleet capacity, including busy workers, without fixed pull quotas.
- Prefer compatible small repairs within a file across rule boundaries; refresh
  older group plans once while preserving admitted issue membership and existing PRs.

- Keep unhealthy seats out of usable fleet capacity while retaining hard process
  limits; recover eligible proven seats before switching on provider probe timing.
- Preserve running minimum capacity through provider probe failures and let idle
  draining seats finish before recovery, preventing drain/stop/start churn.

- Persist verified branch, SHA and test evidence on submissions; accept legacy
  whitespace around `@` consistently across workers, Butler and the dashboard.
  Preserve inline `test_output=...` evidence from legacy seats.
- Reconcile approved ADO delivery against existing PRs before creation; recover
  lost responses without duplicate PRs and distinguish approval from delivery.
- Park repeated reviews of the same SHA with unchanged feedback, recording a
  workflow blocker until an authorized operator resolves and resumes the ticket.

- Separate seat capacity from optional hourly model-run throttles; allow `max_runs_per_hour: null` and wait/resume on explicit limits instead of crashing with pending work.

- Apply submission preflight to legacy code tickets requiring `commit_hash`, catching malformed branch evidence before independent review.
- Verify every repair commit against the registered integration branch, including cumulative changed paths and leak scanning, instead of checking only the last commit.

- Raise structured board-state capacity to 262,144 characters so multi-item intake queues no longer fail at the ticket-text limit; preserve atomic validation and concurrency checks.
- Reconnect event seats after temporary Central transport failures with bounded backoff and preserved cursors, without repeating model runs.

### Added

- Optional Sonar/ADO inventory discovery, explicit fleet member onboarding, and
  durable model-planned multi-issue repair groups with bounded canary admission.
  See [managed intake configuration](docs/managed-intake.md).

- Native managed source counts: confirmed empty sources skip model calls, unchanged
  inputs reuse decisions, and provider failures back off for 15 minutes.
- Configurable local fleet observations, scoped Azure DevOps Git credentials,
  service rendering and bounded event-driven Goose seats. See
  [the configuration and migration guide](docs/managed-intake.md).
- Intake audit fields for model calls, cached decisions, response IDs and retry time.
- Configuration guidance distinguishes Goose CLI seats from the primary Zed
  GUI/IDE workflow using the existing integration.

### Fixed

- Deduplicate idle fleet capacity across registry boards before intake decisions; a busy seat is not counted as spare capacity on another board.

- Event seats deduplicate journal offers by event identity when `updated_at` is absent, allowing later reoffers and review rounds without repeating the same event after reconnect.

- Deliver routing-state journal cues to authorized coordinators through `board_catchup`, so new intake wakes the coordinator without restarting it; ordinary worker visibility remains unchanged.

- Reserve 1,600 output tokens for intake decisions so reasoning models can finish their JSON response; report truncation separately from transport failures without increasing call frequency.

- Intake provider failures retain safe exception classes and HTTP status codes through backoff without logging credentials or upstream error bodies.

- Project registry parsing preserves the configured integration branch for PR
  delivery instead of silently falling back to `main`.
- Central journals routing-state changes so subscribed coordinators discover new
  projects and intake without a restart. Identical writes and findings refreshes
  do not emit these events; state values are excluded from the journal.
- Intake joins each admitted board as a non-working coordinator before the first
  generation-fenced ticket creation, including when its credential is separate.
- Grouped intake verifies the analyzed branch and commit, reuses plans across
  irrelevant transport changes, and skips model calls when its canary cap is full.

- Generated review seats accept complete successful Jest/Vitest evidence for
  JavaScript projects and keep approved branches available for Butler PR delivery.

- Noncritical source findings respect the Central state size bound even when no
  question is being preserved; unknown grouped projects emit one onboarding hint.

- Automatic intake board creation bootstraps a non-working identity before joining
  as coordinator, grants configured member roles, and backs off on failed setup.
- ADO delivery preflight accepts organization usernames in remote URLs while
  still checking repository identity and the exact approved branch SHA.

- Fleet Dashboard keeps Decline available for approved intake until consumption
  and exposes it on intake attention findings, with fresh queue checks and
  existing audit records. System health alerts remain separate.

- Butler excludes terminal tickets from rejection-loop alerts, overflow summaries,
  and current rework demand, so completed reviews no longer appear as active loops.

- Approved source delivery shares a durable attempt guard across refresh and revision
  paths, checks the configured remote branch SHA before Azure DevOps PR creation,
  and reads Central's actual submission history.
- Intake-only ADO connector principals join as non-working coordinators.
- Model-specific fleet budgets preserve worker/reviewer targets and existing seats.
- Stopped seats can restart using fresh registry membership without requiring a
  heartbeat from a process that is not running; live lease protection remains.
- Event-seat generation shares validated model, provider and tier metadata with
  runtime configuration, preventing stale seat capability mismatches.
- Scoped Git helpers accept repeated authentication challenges while refusing
  credential output to terminals and regular log files.

## [5.0.8] - 2026-09-29

This release includes `pursers-central==0.1.5`,
`pursers-client==0.1.6`, `pursers-personal-import==5.0.0`,
`pursers-personal==5.0.8`, `pursers==5.0.8`,
`pursers-wait-bridge==0.1.4`, and
`pursers-acp==0.1.5`.

5.0.8 ships everything listed under 5.0.7. The v5.0.7 tag was never published
to PyPI apart from `pursers-wait-bridge==0.1.4`: its `pursers-acp` wheel kept
version 0.1.4 while its dependency pins moved to the 5.0.7 cohort, so the
publish verifier refused bytes that differed from the 0.1.4 already on PyPI.

### Fixed

- `pursers-acp` is versioned 0.1.5 so it installs alongside the rest of the
  cohort (`pursers-client==0.1.6`, `pursers-personal==5.0.8`,
  `pursers-wait-bridge==0.1.4`).

## [5.0.7] - 2026-09-29

Tagged but not published to PyPI (except `pursers-wait-bridge==0.1.4`);
use 5.0.8.

This release includes `pursers-central==0.1.5`,
`pursers-client==0.1.6`, `pursers-personal-import==5.0.0`,
`pursers-personal==5.0.7`, `pursers==5.0.7`,
`pursers-wait-bridge==0.1.4`, and
`pursers-acp==0.1.4`.

### Added

- Board Butler can own seat management on a host: a single operator-set host
  seat cap (`set_host_seat_cap` Butler command, bound to the authorization
  envelope) authorizes Butler to start, stop, pause, and re-role worker and
  reviewer seats within the cap through a persisted canonical roster. Re-role
  refuses a target whose principal is already active on another seat before
  any host action, and every mutation binds identity, state, and roster
  revision.
- Board Butler connectors accept several secret headers per MCP endpoint
  (for header-gated servers), bounded static headers, a `--connector-config`
  runtime file with file-referenced secrets, and a `--connector-probe` that
  reports tool-set drift without printing secrets.
- Generic source-aware intake: any MCP source is declared in configuration
  (SonarQube first) and becomes deduplicated, routed intake asks with
  source text kept in a bounded untrusted block and optional writeback.
- Board Butler can onboard a project it has not seen before: it resolves the
  repository, clones the project folder, and registers it, with capped retry
  and backoff that survive restarts.
- Boards can set a default ticket tier (`board_dispatch_policy_set` with
  `default_ticket_tier`). A ticket created without an explicit tier takes the
  board default, explicit tiers still win, and boards without the setting keep
  tier 2. The client no longer sends tier 2 when the caller omits it.

### Fixed

- The Fleet release card probes the configured Central URL and derives its
  health endpoint from that origin instead of the plain-HTTP default.
- A Board Butler test no longer depends on the checkout having a local main
  ref, so pull-request CI runs pass.
- Board Butler moves the approved-but-not-landed scan off its hot refresh loop
  and reuses cached findings, so a large board no longer slows every refresh.
- The rollout runbook and read-only rollout doctor handle the defects found in
  the live 5.0.6 rollout: third-party dependency resolution for offline
  installs, Central upgrades with pinned clients, the Fleet environment
  contract, Butler fleet preflight, `./`-prefixed checksum rows, editable
  freeze constraints, and collector-based digest freshness.

### Changed

- The Home runtime wheelhouse lock is refreshed for Linux x86_64 and macOS
  arm64 (PyJWT 2.15.1, sse-starlette 3.5.0).

### Documentation

- The rollout runbook documents the Linux/systemd path and a version-neutral
  host layout: persistent data in one stable service tree, each release as a
  side-by-side venv/assets/source tree, and upgrades that only repoint the
  unit's runtime paths.

## [5.0.6] - 2026-09-28

This release includes `pursers-central==0.1.4`,
`pursers-client==0.1.5`, `pursers-personal-import==5.0.0`,
`pursers-personal==5.0.6`, `pursers==5.0.6`,
`pursers-wait-bridge==0.1.3`, and
`pursers-acp==0.1.4`.

### Added

- Fleet Dashboard has a new visual shell with self-hosted typography, shared
  design tokens, a clearer page frame, and navigation that shows the active
  route, data freshness, and connection state at a glance. Legacy hash links,
  theme and density controls, shortcuts, and focus order are unchanged.
- Every primary Fleet route is redesigned around the question an operator is
  asking. Home leads with team health, human attention, and the next action.
  Work reads as a ledger with ticket detail, timeline, and review handoff.
  Team cards show status, role, model, tier, and current work. Approvals puts
  pending human decisions and review status first and states the consequence
  before each action. Activity is a source-backed timeline with provenance.
  Projects clarifies health and ownership. Settings groups existing controls
  by task and risk.
- Fleet route modules own their renderers and may load allowlisted
  route-owned stylesheets through a single safe asset loader.
- Board Butler can merge an approved submission in autonomous mode when the
  active configuration explicitly authorizes it. The merge is bound to the
  exact approved commit, which must be reachable in the configured
  repository. Configurations created before this authority existed cannot
  inherit it.
- macOS fleet execution provisions per-seat launchd services through a narrow
  per-user adapter with no shell command surface.
- Design contracts for Fleet public display, ticket progress checkpoints,
  seat and project lifecycle, and a controlled sequential-versus-parallel case
  study, plus a documented 5.0.5 visual baseline.
- Workers can persist bounded progress assessments with a completion range,
  confidence, evidence, and revision fencing without renewing their lease.
- Fleet Seats can generate digest-bound cross-board role configurations and a
  copyable setup bundle for applying them safely.
- Fleet Work shows bounded progress, lease time remaining, and assessment
  freshness from source-backed ticket state.
- Fleet Team reports source-backed model usage and cost attribution, while
  unsafe aggregate inputs fail closed.
- Fleet public display mode exposes a read-only, privacy-bounded projection
  with safe aliases and suppresses mixed-cohort alias collisions.
- Board Butler observes Fleet flow signals, including mature-board approval
  state.
- The autonomous Fleet path has an end-to-end acceptance proof across the
  current board scope.
- A validated, redaction-audited Fleet public media pack provides screenshots,
  a storyboard, and a machine-readable manifest.
- The `pursers-registry` command bootstraps `project_registry` on a fresh
  installation.
- Fleet Projects supports guarded project add and remove operations.
- Fleet credentials guides door credential issue, rotation, and revocation.
- The 5.0.6 rollout runbook includes a read-only rollout doctor and explicit
  post-rollout verification checks.

### Changed

- Fleet UI assets are packaged as files instead of inline HTML, and the
  integration manifest tracks the new route assets.
- The Fleet autonomous view no longer labels a desired or authorized
  configuration as active until a fresh, matching runtime state is observed.
- The Butler Active control accepts the guarded `answering_mode` setting.

### Fixed

- The five-second Fleet refresh no longer resets scroll position, focus,
  disclosures, or in-progress reading. Network reads continue while a form is
  being edited, and clean Butler controls accept refreshed server data.
- Wait Bridge and client event subscriptions reconnect when an MCP error wraps
  a transport failure. Previously the subscription could stay disconnected and
  report push as unavailable.
- The CI manifest's live-authority check uses one takeover mode and rejects a
  Central session authenticated as the wrong board, agent, role, or principal.
- Typed MCP ticket errors retain their safe structured detail through the
  client and Personal dashboard instead of being reduced to a generic error.
- Fleet executor readiness and seat-kit checks recognize valid generated Goose
  seats while continuing to reject incomplete capability metadata.
- Registry administration honors each registry's configured home board, and
  onboarding tolerates a pinned memory entry whose optional content is absent.
- Fleet interactive links meet the 44-pixel touch-target requirement, the
  keyboard-help dialog traps and restores focus, and completed search
  navigation clears its query state.
- Fleet Team uses source-backed host mode to distinguish ACP sessions from
  persistent seats instead of inferring lifecycle from host names.
- Board Butler no longer exits on an optimistic board-state conflict; the
  question is deferred and replayed with fresh state.
- Fleet and Board Butler launch templates share explicit runtime, PID, kill,
  and provider-secret paths so their process controls use the same contract.
- The stranded-approvals audit pages oversized ticket statuses safely and
  reuses its reserved audit identity without taking over a live seat.
- Explicit token files take precedence over inherited environment tokens;
  empty explicit files are rejected and startup configuration failures remain
  visible for recovery.
- Fleet project lifecycle conflicts return HTTP 409 on every platform instead
  of 501 on hosts without the macOS worker manager.
- The PyPI publishing workflow accepts the v5.0.6 stable tag.

### Security

- launchd provisioning and restarts fail closed on plist identity mismatches,
  loaded-template drift, unavailable plists, symlinked or non-owner-only
  directories, and invalid fields.
- Approved-merge automation fails closed when the ticket is unreadable, the
  approved commit is unavailable, or the configuration does not grant merge
  authority. Production and pull-request merge rules remain escalation-first.
- Strict review rechecks that reviewer and submitter principals are independent
  when a review lease is renewed.

## [5.0.5] - 2026-09-25

This release includes `pursers-central==0.1.3`,
`pursers-client==0.1.4`, `pursers-personal-import==5.0.0`,
`pursers-personal==5.0.5`, `pursers==5.0.5`,
`pursers-wait-bridge==0.1.2`, and
`pursers-acp==0.1.3`.

### Added

- Board Butler can now run a policy-gated autonomous loop. Versioned command,
  configuration, audit, executor, state, and model contracts connect bounded
  board observations to least-privilege MCP connectors, typed host actions,
  pluggable model runners, durable replay protection, and explicit operator
  holds and vetoes.
- Fleet Dashboard adds accessible Autonomous Butler controls and actual-state
  reporting. Desired state is reconciled across the active WORK registry, and
  displayed state remains tied to the configuration revision that produced it.
- Fleet execution now has a typed, fail-closed host boundary with policy
  generation fences, cumulative approved-batch scope, registry-wide seat
  discovery, and separate worker and reviewer readiness checks.
- CI adds an affected-suite selector and a single repository batch gate. Normal
  changes run focused tests plus the affected manifest, while high-risk and
  release-train work still runs the complete 14-suite manifest.

### Changed

- Board Butler's active path now supports guarded coordinator-question answers,
  OpenAI chat-compatible providers, sandboxed ACP model processes, bounded
  execution time, and validated persisted results without granting model
  clients board or host tools.
- Registry routing carries the exact project board through questions, offers,
  ACP dispatch, and fleet reconciliation. Worker and reviewer availability is
  explicit, incomplete seat inventories are retried, and live board authority
  is required before CI-backed fleet actions proceed.
- Clients bind authenticated sessions to a stable Central instance identity so
  cached cursors, watches, and credentials fail closed instead of crossing a
  replaced service instance.
- Seat and systemd diagnostics now distinguish configuration, manager,
  resource, status, and execution failures; verify the effective executable;
  accept canonical unit paths; and keep unsupported host tests from masquerading
  as product failures.
- Generated CLI and MCP references, integration manifests, delivery metadata,
  and operator guidance now describe the autonomous controls, readiness model,
  validation policy, and recovery paths shipped in this cohort.

### Fixed

- Wait Bridge no longer loses registry-home routing, structured deferred-wait
  failures, or connection accounting across multi-board subscriptions. It also
  keeps claimable work and complete seat inventories reconciled without opening
  duplicate journal connections.
- Board Butler survives subscription authorization races and a full findings
  buffer, preserves the originating board for questions, routes multi-board
  tickets correctly, migrates state across policy changes, and rejects stale
  policy revisions, replayed commands, and mismatched configuration state.
- Fleet and seat administration now preserve human access to escalated
  questions, authorize reviewer readiness correctly, report real systemd
  failures precisely, quote unit paths safely, and reuse registry clients
  sequentially without leaking prior connection state.
- Zed ACP reports deferred wait failures as structured errors, while Fleet
  selectors, autonomous controls, and state projections retain their contract
  and accessibility behavior during live refreshes.

### Security

- Code submissions carry repository-bound proof through the authenticated
  client, preventing a valid-looking but unreachable, stale, wrong-branch, or
  local-only commit from being accepted as reviewable source.
- MCP connectors reject encoded responses, mutable argument snapshots, and
  non-boolean policy decisions. Model-provider references and subscription
  diagnostics are scrubbed so credentials and URI user information cannot
  enter results or logs.

## [5.0.4] - 2026-09-22

This release includes `pursers-central==0.1.2`,
`pursers-client==0.1.3`, `pursers-personal-import==5.0.0`,
`pursers-personal==5.0.4`, `pursers==5.0.4`,
`pursers-wait-bridge==0.1.1`, and
`pursers-acp==0.1.2`.

### Added

- Zed: `/setup` now provisions a local Central, creates or joins the configured
  board, and refreshes the real board tools in the same chat after explicit
  confirmation. The managed identity is supplied automatically, so the first
  `/create` does not require an internal agent name. A new end-to-end guide
  follows one ticket from installation through an independent approval.
- Zed: when no system `uvx` is available, the extension downloads the matching
  `uv` release asset, verifies its published SHA-256 checksum, caches it in the
  extension's private directory, and launches the resolved absolute executable.
  An explicit `uvx_path` remains available for operator-managed installations.
- Board Butler: add a bounded, read-only Board Observer that carries held
  decisions forward, reconciles explicitly linked open questions, reports
  repeated standing decisions and scope drift, and fails closed when its board
  projection is incomplete. Shadow and active modes observe identically; this
  adds no new autonomous action class.
- Operations: add a fail-closed temporary-root janitor for abandoned Pursers
  test directories. It checks age, owner processes, locks, open files,
  environment references, and working directories before quarantining and
  deleting an exact root. CI now refuses to start with less than 10 GB free
  instead of failing later with a misleading test error.

### Changed

- Zed: local setup accepts only an absolute `setup_root`, refuses unrelated or
  incomplete directories, and reports the exact reusable layout it expects.
  Connections to an existing Central can create or join a missing board after
  confirmation and can reuse the authenticated principal's single active seat;
  ambiguous identities are listed instead of guessed.
- Zed documentation now distinguishes native Zed Agent threads, where MCP
  context servers are available, from external ACP-agent threads, where the
  extension is intentionally absent. It also records the Configure dialog's
  replacement behavior, uninstall cleanup, Restricted Mode, and the supported
  recovery paths observed in real installs.
- Release publishing now builds and verifies the complete seven-wheel cohort
  before upload, including filenames, wheel generators, embedded component-lock
  digests, dependency pins, and already-published artifact bytes.
- Board Butler's operator guide now documents shadow behavior, bounded findings,
  the active-mode authorization and hold/veto controls, registry-wide refresh,
  service status, and the fail-closed emergency stop.

### Fixed

- Zed now launches the context server through a verified absolute executable
  path. A bare `uvx` could pass the probe but still fail when Zed spawned it,
  leaving only a broken-pipe error.
- Zed's packaged extension and runtime consumers now pin the current client
  cohort, avoiding installation of a one-release-old client.
- Worker waits periodically reconcile current claimable state with the journal,
  so an offer or broadcast that predates the subscription still reaches an idle
  seat. Permanently unsafe repository routes remain filtered, while a clone that
  has not appeared yet remains retryable.
- Seat administration can reuse the same authenticated principal after an
  interrupted or stale onboarding attempt instead of rejecting the existing
  seat name, while retaining the board's takeover checks.
- Worker startup reports invalid configuration and permission failures as
  concise configuration errors instead of uncaught tracebacks.

## [5.0.3] - 2026-09-21

This release includes `pursers-central==0.1.1`,
`pursers-client==0.1.2`, `pursers-personal-import==5.0.0`,
`pursers-personal==5.0.3`, `pursers==5.0.3`,
`pursers-wait-bridge==0.1.0`, and
`pursers-acp==0.1.1`.

### Added

- Zed: a seat's question now reaches you and can be answered where you are.
  `/watch` ends its turn when a question arrives, which is what lets Zed's own
  completion notification wake you; we add no notification of our own because
  Zed gives an idle thread none. `/answer` then opens a form for the question,
  so you never retype a ticket ID, and `/answer #2` picks between several.
  Declining the form, cancelling it, refusing the permission prompt or closing
  the thread all leave the question unanswered on the board. The write still
  goes through Zed's permission prompt: answering a seat is a write.
- Zed: the plan says who holds each ticket and what it waits on, ordered by
  what needs a human first, then review, then work, then queued. Priorities
  mean something rather than all being high, an idle board says it is quiet,
  and a write is announced by what it does instead of by the tool that does it.
- Zed: a board running several projects is legible as several projects. The
  plan groups what is in flight, and `docs/zed/multi-project.md` shows it.
- Zed: the five commands read like product rather than instructions to a model.
  Zed prints a prompt's body in the thread before any answer arrives, so those
  five strings are the most-read copy the extension has; they used to name our
  tools and arguments. A board summary can also no longer disagree with itself:
  the counts are board-wide and the list below them says it is a subset.
- Zed: `/watch` now shows the fleet's work as a live plan. One entry per ticket
  in flight, refreshed from the subscription that already exists, so a human
  watching twelve seats can read what is moving. The entry count is bounded and
  says so when it overflows; a ticket in review is never shown as completed,
  because ACP has no status that means "waiting on a reviewer". An idle board
  still shows one entry, so quiet reads as quiet rather than as broken.
- Zed: the guide shows what the integration looks like. Six screenshots taken
  through an isolated profile against a throwaway board, each placed at the
  step it illustrates.
- Zed: the guide now covers Restricted Mode. Zed opens an unfamiliar project
  with every MCP server blocked and no log line to explain it, so Pursers shows
  no state dot and no commands until **Trust and Continue** is clicked.
- `docs/zed/research/08-surface-audit.md` records what Zed 1.20.2 actually
  gives an integration, with a citation per row. The finding that shaped this
  release: an ACP `session/update` reaches a thread with no prompt in flight,
  but raises no notification by itself. Zed notifies on the thread's `Stopped`
  event, so ending the turn is the notification. An MCP context server has no
  equivalent channel at all.

### Fixed

- `release_train` no longer moves a version that belongs to another component.
  In a line such as `bridge=0.1.0 client=0.1.0`, the pattern that matches a bare
  version *followed* by a package name claimed the bridge's version for the
  client. A version already bound to a name on its left is now left alone, and
  `pursers-wait-bridge` gained the short alias `bridge` it was the only
  component to lack.
- The wait-bridge test suite cleans up the temporary key directory it has to
  create before importing the module under test. Every run used to leave one
  behind.

## [5.0.2] - 2026-09-20

This release includes `pursers-central==0.1.1`,
`pursers-client==0.1.1`, `pursers-personal-import==5.0.0`,
`pursers-personal==5.0.2`, `pursers==5.0.2`,
`pursers-wait-bridge==0.1.0`, and
`pursers-acp==0.1.0`.

### Added

- Zed: run a Pursers board from Zed's Agent Panel. `pursers-client` ships a new
  `pursers-mcp` stdio MCP server that relays to Central, reads its credential
  from a token file (re-read after an issuer-key rotation), speaks the MCP
  revision Zed negotiates, exposes a curated tool set, and adds five prompts —
  `board`, `create`, `watch`, `evidence`, `answer`. A Zed extension at
  `integrations/zed/pursers-mcp` launches it through `uvx` and configures it in
  Zed's native context-server modal. See [Use Pursers from Zed](docs/guides/zed.md).
- MCP Registry: `server.json` now also lists the `pursers-mcp` stdio server, so
  MCP clients can discover it alongside Central.
- ACP: `pursers-acp` advertises the same five commands, reports configuration
  and authentication problems as agent messages, and carries a prepared entry
  for the ACP Registry.
- Fleet: `seat-kit check` catches seat identity drift (AGENTS.md vs START.md vs
  folder) before a seat onboards under another seat's name.
- Operator tooling: `tools/zed/e2e_isolated.py` proves the whole chain in an
  isolated Zed profile; `tools/zed/export_extension.py` and
  `tools/zed/check_registry.py` produce and validate the registry submission.
- Research: `docs/zed/research/01–07` — Zed's extension API, context servers,
  ACP, UI limits and UX design, publishing rules, prior art, and the AI
  landscape including Zed's Delta.

## [5.0.1] - 2026-09-19

This release includes `pursers-central==0.1.1`,
`pursers-client==0.1.0`, `pursers-personal-import==5.0.0`,
`pursers-personal==5.0.1`, `pursers==5.0.1`,
`pursers-wait-bridge==0.1.0`, and
`pursers-acp==0.1.0`.

### Added

- Central: add `pursers-central rotate-key` and `pursers-central retire-key`
  for zero-downtime issuer key rotation. `rotate-key` publishes a new signing
  key next to the old one and re-signs the given token files in place,
  including multi-header files such as `mcp-remote --header-file` inputs;
  `retire-key` removes the old key only after every `--check-token` file
  verifies against the new one. Central re-reads the JWKS on every request, so
  neither step needs a restart.
- Documentation: add the Add agents, Connect your MCP client, Run a
  multi-agent fleet, Operate Central, Fleet dashboard and Board Butler,
  Security, and Troubleshooting guides, the issuer key rotation manual, and
  generated MCP tool, CLI, and environment references that tests keep in step
  with the code.
- README: rebuild it as a landing page with the recorded ticket-flow and
  wake-don't-poll demos, an animated ticket lifecycle in light and dark
  variants, and measured prompt-cache efficiency.

### Fixed

- Fleet dashboard: report the running revision even when the machine is under
  heavy load, instead of returning `null` when `git` is slow.
- Release workflow: publish `pursers-acp` in its own step so a failed upload
  of that package cannot stop the pinned dependencies from reaching PyPI.

## [5.0.0] - 2026-09-18

This release includes `pursers-central==0.1.0`,
`pursers-client==0.1.0`, `pursers-personal-import==5.0.0`,
`pursers-personal==5.0.0`, `pursers==5.0.0`,
`pursers-wait-bridge==0.1.0`, and
`pursers-acp==0.1.0`.

### Added

- Central: add `pursers-central init` and `pursers-central run` as the packaged
  newcomer path from a PyPI installation to private credentials, a local board,
  and a running authenticated service.
- ACP: publish `pursers-acp 0.1.0` for ACP-capable IDEs and include it in the
  coordinated release manifest.
- Distribution: prepare the Central metadata and `server.json` used for an MCP
  Registry listing.
- Release workflow: build and upload the AionUi extension ZIP and the locked
  Home runtime wheelhouse alongside the Python distributions.
- Central: support TLS certificate and key inputs plus a configurable HTTP Host
  allowlist in the packaged runtime.
- Fleet dashboard: add repository-owned launch and upgrade commands so the
  operator service can follow an exact checkout instead of an untracked host
  script.
- Release checks: compare every approved ticket's content with `main` so an
  approved but unmerged change blocks the release gate.

### Changed

- Packaging: `pursers`, `pursers-personal`, and `pursers-personal-import` are
  classified `Development Status :: 5 - Production/Stable`; every PyPI summary
  uses the Pursers name, and the package READMEs document the real install
  paths instead of pre-release installation gates.
- Personal: the MCP App title and footer read `Pursers Personal` instead of
  `On Board Personal Preview`. The MCP server name is unchanged, so existing
  host configurations keep working.
- Wait Bridge documentation records the measured AionUi 2.2.1 / AionCore
  0.2.1 imported-stdio behavior: bounded waits used poll mode, native
  elicitation was not rendered, and session delivery required the authenticated
  MCP import API with transport fields nested under `mcpServers[].transport`.

### Fixed

- Fleet dashboard: pages no longer jump while you read. The server serves the
  last snapshot while one background refresh runs, so slow Central reads no
  longer time out the 5-second page refresh, and the connection banner is an
  overlay that takes no layout space.
- Personal import: documented commands use the real `pursers-personal-import`
  console script.

### Security

- Fleet dashboard: Board Butler provider validation refuses link-local targets,
  including non-canonical numeric IPv4 forms and DNS names that resolve to
  them, connects only to the validated address, and rejects cross-origin
  redirects (CodeQL `py/full-ssrf`).
- Managed seat configuration and Wait Bridge child-process checks compare
  token fingerprints instead of storing or forwarding raw JWTs.

## [5.0.0b2] - 2026-09-17

This release includes `pursers-central==0.1.0a31`,
`pursers-client==0.1.0a24`, `pursers-personal-import==5.0.0a3`,
`pursers-personal==5.0.0b2`, `pursers==5.0.0b2`, and
`pursers-wait-bridge==0.1.0a17`.

### Changed

- Upgraded the Python MCP SDK pins across central, client, and personal from
  2.1.1 to 2.2.0; CI now verifies the installed SDK version explicitly.

### Fixed

- Seat kit tests: the synthetic door token used by the door tests now carries
  a valid base64url signature segment. PyJWT 2.14.0 (2026-09-11) decodes the
  signature segment even with `verify_signature=False`, so the former literal
  `synthetic-signature` failed with `Invalid crypto padding` and turned the
  `ci` workflow red on every push; production doors were never affected.
- Wait bridge: the lease keepalive's discovery re-join on Codex hosts no longer
  overwrites the seat's dispatch capabilities with `can_work=false,
  can_review=false` while the model is live (inside `a2a_wait` or within the
  idle limit). Only a truly idle Codex seat stops advertising capability. The
  old behaviour made every Codex seat flap between eligible and
  `no_eligible_worker`/`no_eligible_reviewer` on each keepalive tick, so
  Central revoked offers seconds after issuing them.
- Wait bridge and client: a `board_join` refused as an authorization decision
  (`invite required`, `lacks board:<scope>`, `board role not authorized`) is
  now cached for 900 s instead of being retried on every wait cycle, cue, and
  reconnect. One misconfigured Claude Desktop seat (`PURSERS_ROLE=orchestrator`
  with a token lacking `board:coordinate`) and worker seats whose principal was
  invited to one board only had issued more than 17,000 refused joins against
  Central in two days. The bridge classifies these refusals as `denied`, sleeps
  the subscriber for the same window after a permanent home-board failure, and
  `_registry_boards` honors `PURSERS_BOARDS` (`registry` | `home` | list) so a
  seat no longer joins every registry board its credential cannot enter.

## [5.0.0b1] - 2026-09-14

This release includes `pursers-central==0.1.0a30`,
`pursers-client==0.1.0a23`, `pursers-personal-import==5.0.0a3`,
`pursers-personal==5.0.0b1`, `pursers==5.0.0b1`, and
`pursers-wait-bridge==0.1.0a16`.

Built from
[`dc5847395e619359f6ba06e6f8d19fd2a7ec7bd5`](https://github.com/swisspra/Pursers/commit/dc5847395e619359f6ba06e6f8d19fd2a7ec7bd5)
on branch `codex/TK-f5c5239432d4-b1-rc2`; exact-SHA verification passed in
[CI run 34821395493](https://github.com/swisspra/Pursers/actions/runs/34821395493)
and [CodeQL run 34774462558](https://github.com/swisspra/Pursers/actions/runs/34774462558).

### Changed

- Beta release boundary: prepare the reviewed Home integration for final
  exact-candidate source, browser, 201-behavior, CI, and CodeQL verification.
  GitHub release create and edit paths now preserve prerelease status and
  prevent beta tags from becoming the stable latest release.
- Fleet dashboard: rc6 reuses its viewer board client so repeated `/api/fleet`
  requests work.
- Client and seat kit: project-registry entries may declare an exact,
  board-scoped HTTPS `repository_url` for ticket routing. Generated seats fail
  before claim or verification when URL, checkout, board, or operator-ownership
  routing is unsafe. Registry-admin updates now use compare-and-set writes.

### Security

- fleet-dashboard: remediated open CodeQL findings. The seat-config text
  redactor now splits key/separator/value with a linear-time pattern and
  checks the sensitive-keyword alternation in Python, removing polynomial
  backtracking on adversarial whitespace (`py/polynomial-redos`) with
  redaction output unchanged. `stage_central` success logs no longer emit
  the environment-derived staged wheel path; the scrubbed journal and
  result payload still carry it (`py/clear-text-logging-sensitive-data`).
  Test infrastructure hardened: PyPI mock routing compares the URL hostname
  instead of a substring (`py/incomplete-url-substring-sanitization`) and
  script-tag extraction regexes match upper-case tags
  (`py/bad-tag-filter`).

## [5.0.0a26] - 2026-09-11

This release includes `pursers-central==0.1.0a30`,
`pursers-client==0.1.0a23`, `pursers-personal-import==5.0.0a3`,
`pursers-personal==5.0.0a26`, `pursers==5.0.0a26`, and
`pursers-wait-bridge==0.1.0a16`.

### Changed

- Central and Client: add durable, non-pausing worker/reviewer questions to the
  project coordinator, authenticated coordinator inbox and answer routing,
  caller-scoped retry correlation, and targeted answer events for an already
  pending wait. Project ownership and the private host binding gate replies;
  raw protocol persistence is not a claim of cold-host/model wake.
- Wait Bridge: expose the question flow as strict, seat-scoped MCP tools while
  preserving host discovery capabilities. Correlated waits use the existing
  reconnecting subscription and durable cursor; protocol delivery remains
  distinct from host-managed model continuation.
- Central dispatcher: do not recreate review offers while a live review lease
  exists, retire terminal stale review offers before the next review claim,
  and tolerate compacted historical members in `board_list` without hiding
  current authorized boards.

## [5.0.0a25] - 2026-09-08

This release includes `pursers-central==0.1.0a29`,
`pursers-client==0.1.0a22`, `pursers-personal-import==5.0.0a3`,
`pursers-personal==5.0.0a25`, `pursers==5.0.0a25`, and
`pursers-wait-bridge==0.1.0a15`.

### Package summary

- **Central 0.1.0a29:** adds the archive tier, parsed-document cache,
  automatic bloat sweeps, bounded inline histories, journal compaction, and
  health metrics for hot-document size and storage activity.
- **Client 0.1.0a22:** re-takes stable registry seat names after restart,
  reuses per-process board identities, rejects all-skipped registry waits, and
  resyncs from the reset cursor after journal compaction.
- **Wait Bridge 0.1.0a15:** ships the matching Client 0.1.0a22 dependency so
  registry-wide waits recover stable seats and compacted cursors correctly.
- **Personal and meta 5.0.0a25:** ship the matching component pins,
  documentation, dashboard assets, and regenerated component lock. Personal
  Import remains at 5.0.0a3.
- **Seat kit:** follows the Client registry restart and compaction-resync
  contract for generated seats.
- **Fleet Dashboard:** adds the per-board Doors panel and one-click Add project
  flow, requires authoritative admin membership for door actions, and makes
  dashboard tests hermetic for state roots and process inspection.
- **Coordinator:** carries the no-hard-pin dispatcher follow-ups with soft
  preferences, unsafe-identity exclusion, pin clearing, and dead-pin release.

### Added

- Fleet dashboard: add Doors panel (per board x role: copy door string, rotate with new kid, seats on door with last activity) and one-click 'Add project' single action (registry add, board create, door principals, policy defaults, fleet clone) with secret-safe door issuance, same-origin guards, and Cache-Control: no-store.

### Changed

- Central: archive tier keeps the hot board document small — closed/canceled
  tickets older than `archive_after_days` (default 2) move to per-ticket
  archive documents with a compact per-board index, and ticket_get,
  ticket_list, board_snapshot, board_status, briefing, and board_list read
  through transparently. A one-shot idempotent migration (schema_version 8)
  upgrades legacy documents on first load; a generated 5.8 MB legacy document
  shrinks below 100 KB with every archived ticket still readable. Parsed
  documents are cached per board keyed by the store version, read-only calls
  never bump the version or rewrite the blob, and inline
  dispatch/submission/review histories keep the newest
  `inline_history_limit` (default 50) entries with omitted counts while older
  entries live in the archive document. New `board_archive_run` admin sweep,
  an automatic sweep on the reaper timer, `ticket_archived` journal events for
  board admins, journal compaction to the oldest live consumer cursor with a
  500-row retention floor, and healthz per-board hot-document size, archived
  ticket count, and trailing 60s document load/save counters. Client
  `ticket_list(include_archived=True)` passes through and
  `KNOWN_EVENT_KINDS` gains `ticket_archived`.
- Client and seat-kit registry waits now re-take stable seat names after a
  restart, reuse board identities within a process, fail loudly when every
  selected board is skipped, and resync after journal compaction instead of
  waiting blind.
- fleet-dashboard: hermetic tests (state root override, injectable process
  lister). Dashboard state resolves through a lazy `PURSERS_STATE_DIR`
  override, worker directories and lifecycle fences are created only on first
  private write, and process listing degrades to an explicit unavailable
  result when inspection is denied.
- Fleet dashboard door endpoints now require Central's authoritative admin
  membership projection before reading or mutating door material, and dashboard
  tests inject temporary worker roots and process probes for hermetic replay.

## [5.0.0a24] - 2026-09-07

This release includes `pursers-central==0.1.0a28`,
`pursers-client==0.1.0a21`, `pursers-personal-import==5.0.0a3`,
`pursers-personal==5.0.0a24`, `pursers==5.0.0a24`, and
`pursers-wait-bridge==0.1.0a14`.

### Package summary

- **Central 0.1.0a28:** caps per-principal listen streams at a soft limit of
  32 with healthz stream counts and attributed rejected coordinator joins,
  accepts `assigned_to_agent_id=null` to clear a ticket pin, and releases
  unavailable pins after the fallback cycle limit.
- **Client 0.1.0a21:** fails event streams fast until `board_join` and adapts
  to runtimes without the optional event reconnect parameter.
- **Wait Bridge 0.1.0a14:** adds the `pursers-door` issuer (RSA-2048 keys,
  atomic JWKS replacement, one secret-safe `prs1` setup string), accepts one
  `prs1` door at setup with private per-board/per-role credential storage,
  runtime-environment resolution, collision-safe seat-name suffixes, and
  redacted join/status/rotate/forget commands; reuses one bounded HTTP pool
  capped at four Central connections and logs before a poll fallback; waits
  subscribe to holder-targeted ticket updates, label offer/holder/broadcast
  wakes, and claim only verified dispatch broadcasts.
- **Personal and meta 5.0.0a24:** ship the matching component pins,
  documentation, dashboard assets, and regenerated component lock. Personal
  Import remains at 5.0.0a3.
- **Seat kit:** generates door seats whose launchers omit credential and CA
  lines, and its waits subscribe to holder-targeted ticket updates with
  explicit wake labels, home-identity reuse for registry waits, and
  stable-seat takeover intent.
- **Coordinator:** journal watchers join their board as a non-working,
  non-reviewing coordinator before subscribing and report nested subscription
  failures in board health; dispatch-enabled boards get soft `prefer_agents`
  hints instead of hard pins with coordinator, orchestrator,
  coordinator-hosted, and capability-implicit identities excluded;
  subscription-loss recovery waits with jittered backoff capped at 60
  seconds.
- **Central:** re-offer human-resolved work to the requesting seat before normal dispatch.
- **AionUi extension:** v0.1 under `tools/aionui-extension` with Worker and
  Reviewer presets, a Join tab that stores a door through the wait bridge,
  environment-free stdio MCP registration through AionUi's local API, and
  deterministic extension zip builds.
- **CI:** an eleventh suite covers the AionUi extension's vendored schema,
  route adapter, governance contexts, and package secret/path scan.

### Added

- Wait bridge: add `pursers-door` to issue, inspect, rotate, and revoke
  per-board worker/reviewer door credentials with RSA-2048 keys, atomic JWKS
  replacement, and one secret-safe `prs1.…` setup string.
- AionUi extension: add Worker and Reviewer presets plus a Join tab that stores
  a door through the wait bridge, registers an environment-free stdio MCP
  server through AionUi's local API, and builds a deterministic extension zip.

### Changed

- Seat-kit and wait-bridge waits now subscribe to holder-targeted ticket
  updates, label offer/holder/broadcast wakes explicitly, and permit workers
  and reviewers to claim only verified dispatch broadcasts when no live offer
  belongs to another seat. Registry waits reuse the entered home-board identity
  and carry explicit stable-seat takeover intent when joining other boards.
- Coordinator journal watchers now join each board as a non-working,
  non-reviewing coordinator before subscribing, report nested subscription
  failures in board health, and adapt to clients without the optional event
  reconnect parameter. Client event streams now fail fast until `board_join`.
- Coordinator no longer hard-pins tickets on dispatch-enabled boards; it sets
  soft `prefer_agents` hints instead and excludes coordinator, orchestrator,
  coordinator-hosted, and capability-implicit identities. Central now accepts
  `assigned_to_agent_id=null` to clear a pin and releases unavailable pins
  after the fallback cycle limit.
- Wait-bridge Central traffic now reuses one bounded HTTP pool per process,
  caps concurrent Central connections at four by default, and logs before an
  excess board subscription falls back to polling. Coordinator subscription
  loss recovery now waits with jittered exponential backoff capped at 60
  seconds. Central rejects excess per-principal listen streams at a soft cap
  of 32, reports active stream counts through healthz, and attributes rejected
  coordinator joins by principal prefix, agent name, and requested role.
- Wait bridge and seat-kit setup now accept one `prs1` door: the bridge stores
  private per-board/per-role credentials, resolves missing runtime environment
  from them, assigns durable collision-safe seat-name suffixes, and provides
  redacted join/status/rotate/forget commands. Generated door seats omit
  credential and CA lines from their launcher.
- CI manifest: cover the AionUi extension's vendored schema, route adapter,
  governance contexts, and package secret/path scan as an eleventh suite.

## [5.0.0a23] - 2026-09-07

This release includes `pursers-central==0.1.0a27`,
`pursers-client==0.1.0a20`, `pursers-personal-import==5.0.0a3`,
`pursers-personal==5.0.0a23`, `pursers==5.0.0a23`, and
`pursers-wait-bridge==0.1.0a13`.

### Package summary

- **Central 0.1.0a27:** keys reviewer exclusion, claimed-ticket cancellation,
  and private-memory visibility to the exact seat identity, and rejects active
  seat-name collisions unless an intentional takeover is requested.
- **Client 0.1.0a20:** carries exact seat identity through the affected
  authorization and memory contracts and makes collision refusal the default
  while allowing stable-seat runtimes to opt in to takeover.
- **Wait Bridge 0.1.0a13:** uses plain HTTP for same-machine loopback Central
  connections, retains optional private-CA support for remote TLS, and opts in
  when resuming its stable seat identity.
- **Personal and meta 5.0.0a23:** ship the matching component pins, local HTTP
  defaults, documentation, dashboard assets, and regenerated component lock.
  Personal Import remains at 5.0.0a3.
- **Seat kit:** generates plain-HTTP loopback configuration without local CA
  environment lines, preserves optional remote CA configuration, and opts in
  when intentionally resuming a generated stable seat.
- **Fleet Dashboard tooling:** uses the loopback HTTP transport by default and
  keeps managed seat configuration aligned with the new local-versus-remote
  deployment boundary.
- **Coordinator:** uses loopback HTTP by default and explicitly resumes its
  stable identity without weakening collision refusal for fresh seats.
- **Worker runtime:** applies exact-seat identity rules, uses loopback HTTP by
  default, and opts in only when resuming a stable runtime seat.
- **Docs:** add the deployment transport decision: HTTP for same-machine
  loopback, port forwarding for remote seats, and public certificates only for
  a genuinely shared server.

### Changed

- Central identity checks now use the exact seat (`agent_id`) for reviewer
  self-exclusion, claimed-ticket cancellation, and private-memory visibility.
  Multiple worker or reviewer seats may share one bearer principal without
  inheriting each other's authority or private memories. Existing private
  memories that predate `author_agent_id` retain principal visibility until
  rewritten.
- `board_join` and `board_onboard` refuse a fresh active seat-name collision
  under the same principal and emit `seat_name_collision` to board admins.
  Intentional re-takeover requires `allow_takeover=true`; stale and retired
  seats remain reclaimable without it. `BoardClient` context startup defaults
  to collision refusal, while the wait bridge, worker runtime, coordinator,
  and generated seat CLI opt in when intentionally resuming a stable seat.
- Central, client, wait-bridge, coordinator, dashboard, simulation, and seat-kit
  defaults now use plain HTTP on loopback. Remote seats use port forwarding;
  optional private-CA configuration remains available only for explicit remote
  TLS deployments (TK-64e7bef5f4eb).

## [5.0.0a22] - 2026-09-06

This release includes `pursers-central==0.1.0a26`,
`pursers-client==0.1.0a19`, `pursers-personal-import==5.0.0a3`,
`pursers-personal==5.0.0a22`, `pursers==5.0.0a22`, and
`pursers-wait-bridge==0.1.0a12`.

### Package summary

- **Central 0.1.0a26:** adds attributed ticket annotations, structured
  `needs_human` requests and resolution, ticket park/unpark and claim gating,
  fleet-safe Registry Doctor and clone preflight hardening, backlog
  re-surfacing, and coordinator failure isolation.
- **Client 0.1.0a19:** carries the annotation, human-request, park, claim-gate,
  registry Doctor, and current event contracts while preserving exact Central
  claim-refusal messages for worker seats.
- **Wait Bridge 0.1.0a12:** delivers pending human requests through declared
  MCP elicitation capabilities, gates lease keepalive on model liveness, and
  preserves recoverable cursor clamping. Empty `elicitation: {}` remains
  form-only.
- **Personal and meta 5.0.0a22:** ship the human-request dashboard and guarded
  resolver, exact elicitation capability handling, credential-field safety,
  fleet-wide or dedicated seat semantics, and the regenerated component lock.
  Personal Import remains at 5.0.0a3.
- **Seat kit:** makes `--board` optional, adds `--registry-board`, persists the
  fleet selector, preserves virtual-environment interpreters, and repairs
  non-fast-forward upgrades without discarding seat work.
- **Fleet Dashboard tooling:** adds actionable Registry Doctor and clone
  preflight evidence, form-safe refresh and Resume controls, clone repair,
  ticket annotations, and schema-generated "Waiting for you" forms.
- **Coordinator:** isolates unreachable boards, retries with bounded backoff,
  reports stale findings, surfaces broadcast backlog, and routes human-request
  events without claiming work.
- **Docs:** reconciles the English and Thai manuals, architecture briefings,
  What's New timeline, release boundary, package versions, and operator
  guidance to the 5.0.0a22 train.

### Added
- Registry operations: `fleet: false` marks operator-only projects; Doctor
  reports per-check severity/scope and actionable duplicate-seat evidence, and
  `seat_admin.py dedupe` safely plans or commits duplicate-principal cleanup
  across active fleet boards (TK-f814e9bf3dde).
- Fleet dashboard: registry clone preparation now performs a non-interactive
  origin preflight, reports it in Doctor, supplies a launchd-safe git
  environment, and surfaces scrubbed subcommand/stderr diagnostics instead of
  bare exception names (TK-4c676bdba0ea).
- Central and client: attributed, bounded ticket annotations let administrators
  and coordinators attach notes, decisions, authorizations, or operator-run
  evidence without claiming or submitting; reviewer context, board digests, and
  the fleet dashboard expose the annotations (TK-1afa7f1ae8bb).
- Central and Client: workers can release a lease into the structured
  `needs_human` state with `ticket_request_human`; admins and coordinators can
  accept, decline, park, cancel, or dismiss the request with
  `ticket_human_resolve`. Pending questions appear in bounded briefings and
  remain excluded from claim and dispatch until reopened (TK-75275d51735f).
- Central/client: coordinators and board admins can park open or submitted tickets;
  parked tickets remain visible but are neither offered nor broadcast until unparked.
- Central: claim-gate refusals and ticket park/unpark transitions are journaled with
  seat attribution for operational attention views.
- Wait bridge + fleet dashboard: `needs_human` human requests are delivered to the
  host the human already sits in. New bridge tool `board_human_requests` lists pending
  requests and, when the MCP client declared elicitation (spec 2026-07-28), returns an
  `InputRequiredResult` with one `elicitation/create` per request — form mode carries
  the ticket's `requested_schema` verbatim plus a mandatory `disposition` enum
  (`reopen|park|cancel`), url mode is used when the request carries a URL, and a mode
  the client did not declare is never sent. Clients without elicitation receive the
  list plus `answer=`/dashboard fallback instructions. `human_input_requested` /
  `human_input_resolved` wake orchestrator seats, `board_digest` shows a
  `human_requests` section that `board_digest_ack` clears, and the dashboard hub gains
  a "Waiting for you" panel with schema-generated inline forms (string/number/boolean/
  enum/multi-enum, defaults, required), a disposition selector, and
  `POST /api/human/resolve` behind the same-origin loopback guard
  (TK-c5b7fef1ee2d). Required fields, primitive enum/oneOf defaults and titles,
  and array `items.enum` defaults/minimum selections are enforced by the
  renderer. The bridge treats empty `elicitation: {}` as form-only and returns
  and logs the SDK-parsed raw declaration. Its shared bridge/dashboard guard
  blocks only secret/credential fields (passwords, API keys, access tokens, and
  payment credentials); names, email addresses, usernames, ordinary prose, and
  file deliverables remain form-safe (TK-766ef9515d69).
- Dispatcher: unclaimed broadcast tickets are re-surfaced to idle identities on a
  cadence (`PURSERS_BACKLOG_RESURFACE_INTERVAL_S`, default 600 s) and re-offered after
  the board's `broadcast_reoffer_s`; coordinator identities are never offered work
  (TK-968b2d34c06c).
- Fleet dashboard: the fleet clone endpoint populates the working tree and repairs an
  empty clone instead of refusing it as dirty (TK-416e256f9c72).

### Changed
- Registry Doctor now segments bounded ticket scans by active status, reports
  exact omissions, and treats a missing fleet clone as fleet-critical only
  when recent fleet work exists; advisory WARN/INFO checks no longer make the
  overall fleet result fail (TK-f814e9bf3dde).
- Central: offer-based boards now enforce worker and reviewer offer ownership at
  claim time; eligible broadcast claims and admin/coordinator recovery bypasses remain.
- Client/seat-kit: claim-gate tool errors preserve Central's exact message so seats
  return to waiting without retrying an unoffered or parked ticket.
- Wait bridge: background lease keepalive renews only while the stdio session shows
  model liveness (`PURSERS_KEEPALIVE_IDLE_LIMIT_S`, default three claim TTLs); idle
  keepalive pauses with a `lease_keepalive_paused` cue and keepalive-only claims are
  flagged in Needs-attention (TK-b51fd3674ab7).
- seat-kit: `--python` keeps the virtual-environment interpreter instead of resolving
  the symlink to the bare CPython; `--upgrade` no longer aborts on a non-fast-forward
  seat clone (TK-35b6f1c9f373).
- Fleet dashboard / seat-kit: a seat's home board may now be blank, meaning the seat
  serves every active registry board (`boards=registry`); a named home board now
  means the seat is dedicated to that board only (`boards=home`). The bridge binds to
  the registry board (`pursers` by default, `--registry-board` in seat-kit) when the
  home board is blank. Managed host configs persist the selector as
  `PURSERS_BOARDS` / `PURSERS_HOME_BOARD` so discovery round-trips; legacy blocks
  without the marker keep their fleet-wide scope. Generated `bin/board.sh` exports
  `PURSERS_BOARDS`, and `board.py wait --boards` defaults to it.
- Fleet dashboard: dedicated seats' prompts now pass `boards=["<home board>"]` instead
  of the string `"home"`, which the wait bridge rejects.

### Fixed
- Coordinator: isolate registry-board join/read failures as `board_unreachable`
  home findings, preflight main/intake scopes into shadow mode, and retry an
  unreachable home board in-process with capped exponential backoff. The fleet
  dashboard now surfaces findings stale for more than 15 minutes
  (TK-758574bd4db1).
- Fleet dashboard: timer-driven panel refreshes (fleet, detail, overhead, config, hub,
  attention, seats) no longer wipe form input; refresh pauses while a form has focus
  or unsaved input and resumes from a fixed "Resume" pill or the status line.

## [5.0.0a21] - 2026-09-06

This release includes `pursers-central==0.1.0a25`,
`pursers-client==0.1.0a18`, `pursers-personal-import==5.0.0a3`,
`pursers-personal==5.0.0a21`, `pursers==5.0.0a21`, and
`pursers-wait-bridge==0.1.0a11`.

### Package summary

- **Central 0.1.0a25:** adds agent retirement and automatic stale-seat
  lifecycle handling; dispatches only to live seats with fair rotation,
  durable offer deadlines, and visible dispatch history; defaults joins from
  reviewer membership; and enforces the reduced tool surface.
- **Client 0.1.0a18:** bounds oversized submit notes with explicit truncation
  metadata and carries the current registry, lifecycle, and tool contracts.
- **Wait Bridge 0.1.0a11:** batches large catch-up windows with monotonic
  progress, compaction and cursor clamping, and returns deadline-bounded partial
  results without losing the next cursor.
- **Personal and meta 5.0.0a21:** keep the Personal `memory_*` API active for its
  shipped UI caller, remove `ticket_terminate`, and ship the regenerated
  component lock. Personal Import remains at 5.0.0a3.
- **Fleet Dashboard tooling:** adds Config-page seat import, Doctor for one or
  all seats, fleet-clone registry ownership, and a loopback Release & Operations
  panel for release status, immutable confirmed plans, Central staging,
  publish dispatch, kickstart, dashboard restart, and seat restart checks.
- **Seat kit:** generates fleet-owned clone workflows and refuses the operator
  checkout as a worker directory.
- **Coordinator:** reports live-seat dispatch rotation, rehydrated offer
  deadlines, and dispatch history in Needs attention.
- **Worker runtime:** follows the same live-seat, fleet-clone, reduced-tool, and
  bounded wait/submit contracts as interactive seats.

### Added

- Added the local Fleet operations runbook and the Config-page import/Doctor
  workflow for one seat or the full fleet.
- Added the Release & Operations panel with read-only tag, CI, PyPI, GitHub
  Release, Central-version, and restart telemetry plus guarded operator jobs.

### Changed

- Dispatcher offers now target live seats only, rotate fairly, preserve
  server-side offer deadlines across ASGI restarts, and expose dispatch history.
- `a2a_wait` catch-up is batched and compacted with guaranteed progress,
  deadline-honoring partial returns, and cursor clamping.
- `agent_retire` and automatic stale-seat retirement make retire-all-inert
  explicit; `board_join` derives its default role from reviewer membership.
- The Personal `memory_*` family remains supported because the Personal UI is a
  shipped caller. `ticket_assign` is retained only as an admin escape hatch.

### Removed

- `agent_nudge`; autonomous Dispatcher offers are the sole targeted wake path.
- `board_get_briefing`; use bounded `board_status` and `board_snapshot` views.
- `ticket_terminate`; use `ticket_cancel` for role-authorized cancellation.

### Migration

- Set `fleet_clone_dir` for each project in the Config page Registry card and
  run seats only from that fleet-owned clone, never the operator checkout.
- `PURSERS_LEGACY_TOOLS` no longer restores `agent_nudge`,
  `board_get_briefing`, or `ticket_terminate`; migrate callers to Dispatcher
  offers, `board_status` / `board_snapshot`, and `ticket_cancel` respectively.

## [5.0.0a20] - 2026-09-05

This release includes `pursers-central==0.1.0a24`,
`pursers-client==0.1.0a17`, `pursers-personal-import==5.0.0a3`,
`pursers-personal==5.0.0a20`, `pursers==5.0.0a20`, and
`pursers-wait-bridge==0.1.0a10`.

### Package summary

- **Central 0.1.0a24 and Client 0.1.0a17:** share one complete event-kind
  vocabulary, including claim-TTL, dispatch, deprecation, and review-lease
  events. Unknown requested kinds are dropped with one warning while known
  kinds remain subscribed, so vocabulary drift cannot disable push-wait.
- **Wait Bridge 0.1.0a10:** subscribes only to event kinds accepted by both the
  client and Central. Subscription failures are retained in bridge stats until
  a healthy push return clears them.
- **Personal and meta 5.0.0a20:** ship the updated component pins, dashboard,
  documentation, and regenerated component lock; Personal Import remains at
  5.0.0a3.
- **Fleet Dashboard tooling:** surfaces bridge subscription failures in Needs
  attention as `push unavailable: <reason>` instead of leaving them only in
  stderr.

### Migration

- The deprecated-tool compatibility path (`PURSERS_LEGACY_TOOLS` and
  `capabilities.legacy_tools`) remains available in a20. Its removal is tracked
  separately and is not part of this release.

### Fixed

- Restored subscription-first push-wait after claim-TTL cues introduced an
  event-kind mismatch that made deployed bridges fall back to polling.
- Made future event-kind skew fail open without discarding known subscriptions,
  and added cross-package plus real-Central coverage for the full bridge kind
  set.
- Exposed per-seat push failures through bounded bridge stats and Fleet Needs
  attention, with automatic clearing after a healthy push return.

## [5.0.0a19] - 2026-09-05

This release includes `pursers-central==0.1.0a23`,
`pursers-client==0.1.0a16`, `pursers-personal-import==5.0.0a3`,
`pursers-personal==5.0.0a19`, `pursers==5.0.0a19`, and
`pursers-wait-bridge==0.1.0a9`.

### Package summary

- **Central 0.1.0a23:** admits existing `admin`, `member`, and `reviewer`
  memberships at coordinator/orchestrator joins and applies the same membership
  rule to narrow `board:coordinate` and `board:intake` operations.
- **Wait Bridge 0.1.0a9:** distinguishes a connector token that is absent from
  one that resolves to a different principal, while preserving the existing
  split-identity fail-closed behavior.
- **Personal and meta 5.0.0a19:** ship the matching package pins, dashboard,
  documentation, and component lock; Client remains at 0.1.0a16 and Personal
  Import remains at 5.0.0a3.
- **Fleet Dashboard tooling:** writes the connector token-file value into managed
  Codex and Goose bridge environments, and Doctor verifies the literal, both
  Central-resolved principals, and the exact stdio launch environment.

### Migration

- The deprecated-tool compatibility path (`PURSERS_LEGACY_TOOLS` and
  `capabilities.legacy_tools`) is retained through a19; physical removal moves
  to a20.

### Fixed

- Coordinator and orchestrator joins now admit existing `admin`, `member`, and
  `reviewer` board memberships consistently. The same membership rule applies
  to narrow `board:coordinate` and `board:intake` operations; token scopes
  remain the action-authority boundary, and coordinate-only joins still cannot
  consume invites or change membership. Coordinate-only credentials may update
  ticket dispatch requirements under the existing creator/admin rule, while
  dispatch-policy changes remain restricted to admin memberships.
- Codex and Goose wait bridges no longer depend on GUI hosts forwarding the
  HTTP connector token into stdio subprocesses. Managed configs carry the
  token-file value in their private env block, startup distinguishes a missing
  connector token from a real mismatch, and Doctor probes the host launch plus
  Central-resolved principal identity without exposing token contents.

## [5.0.0a18] - 2026-09-05

This release includes `pursers-central==0.1.0a22`,
`pursers-client==0.1.0a16`, `pursers-personal-import==5.0.0a3`,
`pursers-personal==5.0.0a18`, `pursers==5.0.0a18`, and
`pursers-wait-bridge==0.1.0a8`.

### Package summary

- **Central 0.1.0a22:** adds dispatch-aware offers, explicit seat roles,
  orchestrator digests, and the audited legacy-tool visibility policy.
- **Client 0.1.0a16:** declares seat capabilities and roles, handles targeted
  offer waits, and keeps wait-bridge and connector token identity aligned.
- **Wait Bridge 0.1.0a8:** adds orchestrator mode, role-safe push waits, and
  background lease keepalive while hiding deprecated tools unless legacy
  compatibility is enabled.
- **Personal and meta 5.0.0a18:** ship the matching dashboard, setup, Doctor,
  packaging, and release-lock updates; Personal Import remains at 5.0.0a3.
- **Fleet Dashboard and seat-kit tooling:** add capability and dispatch controls,
  explicit role generation, split-identity diagnostics, and reviewer safeguards.

### Migration

- Set `PURSERS_ROLE` explicitly to `worker`, `reviewer`, or `orchestrator` for
  every seat.
- Use one token identity per seat for both its wait bridge and board connector.
- Set `PURSERS_LEGACY_TOOLS=1` only when deprecated tools are still required;
  this compatibility path remains available through a18 and is removed in a19.
- **a19 addendum:** compatibility is retained through a19; removal moves to a20.

### Added

- Background lease keepalive in the wait bridge: held work and review claims are
  renewed process-wide at about 40% of the lease TTL, independent of whether the
  seat is inside `a2a_wait`; a lost claim is surfaced once instead of failing at
  submit. Board claim TTL is now adjustable live by an admin or coordinator, and
  claims carry a successor continuation hint (previous holder and branch) so a
  new holder resumes instead of restarting.
- Fleet Dashboard seat capability controls (`tier_max`, skills, work/review gates,
  model, and provider), connector-derived skill suggestions, Central drift checks,
  and per-board dispatch policy, capability-gap, current-offer, and offer-timeline
  panels.
- Dispatch-aware waits and generated seats now declare tier, skills, work,
  review, host, model, and provider capabilities at join/reconnect. Workers and
  reviewers wake only for their own offers (plus held-ticket lease events),
  while boards without dispatch retain legacy broadcast behavior. Offer
  returns use `reason=offer` and carry expiry, tier, and required skills;
  orchestrator digests expose dispatch state, offers, and unassignable reasons.
- Hide-unless-legacy capability mechanism in Central and Wait-Bridge: seats can declare `capabilities={"legacy_tools": true}` in `board_join` or `board_onboard` to view deprecated tools. Operators can set `PURSERS_LEGACY_TOOLS=1` to force legacy tools to remain visible across all connections.
- Comprehensive tool surface audit document: `docs/tool-surface-audit.md` covering 7-day usage telemetry across all 5 caller roles, repository caller inventory, 2-view consolidation architecture (`board_status` + `board_snapshot`), and a ticket-ready a19 removal backlog.
- Orchestrator mode for the wait bridge (`PURSERS_ROLE=orchestrator`): runs a continuous background subscription across all active registry boards, buffering journal events in a bounded ring buffer (5000 events) and refetching changed tickets via side-effect-free (`touch=false`) catchup with zero board writes while idle.
- Instant non-blocking MCP tools for leaders/orchestrators (Claude Desktop, Claude Code): `board_digest` (returns tickets, new tickets, status transitions, review details, and `branch_and_commit` note on close), `board_digest_ack` (advances the acknowledged cursor), `board_watch`, and `board_unwatch`.
- Best-effort MCP resource updates (`board://<home_board_id>/digest`) emitted whenever new events arrive in the digest buffer.
- Persistent orchestrator state file (`~/.pursers/wait-bridge/orchestrator_state_<board>.json`) preserving cursors and event buffer across bridge restarts.
- Seat config and Fleet Dashboard UI support for role `orchestrator` with custom prompt renderer preventing `a2a_wait` and ticket claims.

### Deprecated

- **Tool Surface Audit & Deprecation (a18, TK-2ffa16368cbb):** 10 superseded, redundant, or unused Central tools are deprecated in a18 and hidden from `tools/list` by default, saving ~1,500 context tokens per turn across all seats:
  - `agent_nudge`: superseded by autonomous Dispatcher offers (TK-10da96af6455).
  - `board_get_briefing`: redundant with `board_snapshot` and `board_status`.
  - `ticket_terminate`: superseded by `ticket_cancel`.
  - `ticket_assign`: superseded by autonomous Dispatcher assignment; preserved for admin escape hatch.
  - `memory_checkpoint`, `memory_handoff`, `memory_links`, `memory_read`, `memory_search`, `memory_unpin`: specialized memory family with 0 model seat read calls in 7 days; moved behind capability negotiation. (Note: `memory_write` with 102 calls and `ticket_unclaim` with 138 calls remain visible core tools).
  - Deprecated tools remain callable for backward compatibility in a18. Invocations emit a `_deprecated: true` annotation and a one-time journal warning per caller (`deprecated_tool_warning`). Warning idempotency survives journal compaction in a journal-local 4,096-entry, oldest-sequence-first bounded summary. Physical removal is scheduled for a19.

### Fixed

- `board_join` and `board_onboard` now persist an explicit seat role instead of
  inferring reviewer behavior from token scopes. Review-scoped worker tokens
  therefore continue to wait for claimable work. Worker declarations require
  `board:write`, reviewer declarations require `board:review`, and coordinator
  or orchestrator declarations require `board:coordinate`. Default capabilities
  are role-safe; hybrid work/review seats are rejected.
- Codex seat configuration now uses one token identity for the wait bridge and
  HTTP board connector. The bridge fails closed and Doctor reports
  `split identity` when the two token sources differ. Worker and reviewer
  connector pairs now coexist without overwriting each other.

## [5.0.0a17] - 2026-09-04

This release includes `pursers-central==0.1.0a21`,
`pursers-client==0.1.0a15`, `pursers-personal-import==5.0.0a3`,
`pursers-personal==5.0.0a17`, `pursers==5.0.0a17`, and
`pursers-wait-bridge==0.1.0a7`.

### Added

- Atomic review leases use the board's configured work-lease TTL (900 seconds
  by default) and prevent duplicate verification across the
  fleet. Central now provides `ticket_review_claim` and optional
  `ticket_review_release`, renews review leases through `lease_renew`, exposes
  review state in ticket reads/lists, and emits push-wait cues for claim,
  expiry, and release.
- Client and generated reviewer seats support review claim/renew/release and
  unclaimed-only listing; reviewer approve/reject claims first and returns to
  wait on a structured `review_already_claimed` conflict.
- The loopback Fleet Dashboard now has a top-level Config page for seat
  inventory, diff-before-apply setup, timestamped backups, restart guidance,
  one/all Doctor jobs, wait-bridge install/upgrade, and read-only registry seat
  coverage. New `/api/config/*` writes are loopback-only, journaled locally,
  and never return JWT contents to the browser.

### Fixed

- Repository hygiene (`TK-2266327730b6`) now runs the generic leak scanner in
  CI and scrubs identifying local paths without exposing operator markers.
- Wait-bridge version and discovery repair (`TK-3b94ad0eedeb`) derives CLI and
  MCP server versions from package metadata, resolves configured and uv-tool
  shims outside `PATH`, and shows stale version strings as a Config-page WARN.
- Generated reviewer seats now include a shared HARD-verify checklist, an
  exact-SHA `board.sh verify` helper, evidence-gated approval, and mandatory
  non-empty rejection fixes. Shipped leak rules are generic; operator-specific
  regexes load from `~/.pursers/leak-markers.txt` (or
  `PURSERS_LEAK_MARKERS_FILE`) without printing their values.
- Review-lease journal kinds now come from one `pursers_client` contract used
  by Central, the wait bridge, and generated seats. Reviewer backlog cues now
  exclude submissions reserved by another live reviewer.
- The Config doctor distinguishes installed, pinned, and PyPI bridge versions,
  validates bearer-token and token-file setup, and reports private-CA and dead
  `nvm` connector hazards accurately.
- The wait bridge derives its CLI and MCP server version from installed package
  metadata, with a release-checked source-tree fallback.
- Headless worker and reviewer runtimes select claimable versus submitted waits
  from their configured runtime role, independent of broader token scopes.
- `a2a_wait(wait_for="auto")` now derives reviewer waits from the joined role,
  wakes reviewers only for submitted/review work, suppresses unchanged backlog
  cues after their first process-local return, and reports whether each return
  came from the journal, backlog, or timeout.
- `BoardClient.events()` now owns MCP listen scopes in a dedicated producer
  task, and generated seats close the event stream explicitly after one cue,
  preventing early-exit cancel-scope errors and false nonzero wait exits.

- Generated seat-kit CLI waits now subscribe to every active project-registry
  board with cursor maps and route follow-up verbs through `--board`.

## [5.0.0a16] - 2026-09-04

This release includes `pursers-central==0.1.0a20`,
`pursers-client==0.1.0a14`, `pursers-personal-import==5.0.0a3`,
`pursers-personal==5.0.0a16`, `pursers==5.0.0a16`, and
`pursers-wait-bridge==0.1.0a6`.

### Added

- Subscription-first wait design and host profiles
  (`TK-10cea5ba067a`): Codex/Codex CLI 620s/560s, Goose 300s/270s,
  Claude Desktop 240s/200s, and Claude Code/headless 21,600s/21,540s,
  with five-minute Claude Code progress notifications and immediate
  `timed_out=true` re-arm using the returned cursor.
- Central side-effect-free wake refetch and subscribed-seat liveness
  (`TK-fb29d1de526b`), plus the subscription-first wait bridge
  (`TK-75bc6cdc2405`) using `BoardClient.events()` reconnect/dedup,
  per-board degradation, host-aware ceilings, and separate model-visible
  wait-return metering.
- Generated CLI/Goose seats now provide `board.sh wait` on
  `subscriptions/listen` (`TK-d08152560570`). The default path is push;
  the current explicit poll-only compatibility flag is `--poll`.
- Local English and Thai manuals, the Thai architecture briefing, and a
  standalone `docs-local/whats-new.html` now describe the a16 candidate.

### Changed

- Idle waits no longer use a Central timer loop. After the subscription
  race-closing drain, a seat with no claims makes zero Central calls; a
  waiting seat with claims renews only those exact leases at the
  TTL-derived interval.
- Polling is an explicit fallback only:
  `PURSERS_WAIT_MODE=poll` for the wait bridge or
  `board.sh wait --poll` for a generated CLI seat. A bridge subscription
  failure degrades only that board for the current call, logs the failure,
  and retries push on the next re-arm.

### Follow-ups

- `TK-011d4336785a` corrects merged per-seat cue authorization.
- `TK-a6cd4fc8d082` reworks the headless worker and reviewer runtime around
  subscription cues and side-effect-free refetch.

## [5.0.0a15] - 2026-09-01

This release includes `pursers-personal==5.0.0a15`, `pursers==5.0.0a15`, and
`pursers-wait-bridge==0.1.0a5`.

### Fixed

- `setup` field bugs from terminal-host usage: the quit-Claude-Desktop gate now
  applies only when the target really is Desktop's config; unknown host ids no
  longer dead-end; a no-`--apply` run is a true plan that writes nothing; apply
  failures no longer leak orphan profiles, and `profiles list` / `profiles
  prune --orphaned` clean up existing ones; `--version` now reports package
  metadata.
- More central validation messages pass through the Personal facade allowlist
  (scope enum and the bounded max_bytes family).
- Wait-bridge completes the MCP initialize handshake unconditionally: board
  join is deferred, and auth/connectivity problems surface as classified
  per-call tool errors instead of a silent process exit.
- Coordinator: `board-degraded` now means real call failures only; persistent
  snapshot truncation became a daily `board-large` info finding pointing at
  journal compaction, and identical findings no longer stack.

## [5.0.0a14] - 2026-09-01

This release includes `pursers-personal==5.0.0a14`, `pursers==5.0.0a14`, and
`pursers-central==0.1.0a19`.

### Added

- Central runtime health hardening after a live healthz-500 incident
  (proximate cause: sqlite "unable to open database file" under file-descriptor
  pressure): a `runtime_health` module, full-detail healthz/tool error logging
  in machine-readable single lines, and a concurrency/disconnect stress
  regression that holds healthz at 200 under a 128-FD limit.
- Dashboard Workers tab: click-to-add API workers with OpenAI-compatible
  presets, API keys stored in the macOS Keychain (never on disk), Test button,
  and start/stop lifecycle; worker runtime gained the keychain key source and
  graceful SIGTERM during long waits.
- Worker tier filtering: `tier:light|standard|heavy` ticket tags,
  per-worker `max_tier` and assigned-first claiming, and tier-aware
  coordinator dispatch.
- Session context-pressure panel (overhead v2): per-poll estimated tokens per
  seat with trend and compact-recommendation badges.

## [5.0.0a13] - 2026-09-01

This release includes `pursers-personal==5.0.0a13`, `pursers==5.0.0a13`, and
`pursers-central==0.1.0a18`.

### Added

- Coordinator phase 3: structured intake — a deterministic classifier turns
  one-line asks (`coordinator_intake` board state) into well-formed tickets
  under the operator's approval matrix: auto-create only for docs/tests/
  read-only/reproduced-bug categories on personal-domain boards, drafts with
  next-action findings for everything else. Consume-once idempotency with
  collision hardening, client and server rate limits, opt-in via
  `--enable-intake`.
- Central: narrow `board:intake` capability — ticket creation journaled with
  intake origin plus state writes restricted to intake keys; every other
  mutation stays denied for the coordinator principal.

## [5.0.0a12] - 2026-08-31

This release includes `pursers-personal==5.0.0a12` and `pursers==5.0.0a12`.

### Added

- MCP App Link Explorer: per-project ticket-memory-file-tag links from
  `memory_links` with copy actions, served by a new bounded read-only
  projection.
- Fleet Dashboard Timeline, Changes, and Ticket Flow views with a keyboard
  filter — all read-only and bounded.

## [5.0.0a11] - 2026-08-31

This release includes `pursers-personal==5.0.0a11`, `pursers==5.0.0a11`, and
`pursers-central==0.1.0a17`.

### Added

- Coordinator phase 2: shadow-by-default dispatch writes — targeted nudges and
  atomic force-assign at the escalation thresholds, with idempotency op-keys,
  rate limits, a circuit breaker back to shadow, and full audit findings.
- Central: atomic `ticket_assign` (open/unclaimed/expected-assignee
  preconditions) and exact-recipient `coordinator_nudge` /
  `coordinator_assignment` journal kinds.
- Coordinator integration watch: `--integration-watch-since` watermark with
  visible suppression counts and an `unverifiable-commit` classification.

## [5.0.0a10] - 2026-08-31

This release includes `pursers-personal==5.0.0a10`, `pursers==5.0.0a10`,
`pursers-central==0.1.0a16`, and `pursers-wait-bridge==0.1.0a3`.

### Added

- Coordinator phase 1 (`tools/coordinator/`): read-only findings engine —
  stale/starved/abandoner detection with the approved thresholds, an
  escalation ladder that records the would-be force-assignee, integration
  watch (`integration_ref` ancestry + `no-merge-needed`), a privacy gate fed
  from a private terms file, findings in board state, and digest memories.
  Plus a dispatch simulation harness replaying real history.
- `tools/board_move/`: offline board export/import between central instances
  with principal mapping, scrub gate, and dry-run-by-default — the migration
  path for splitting trust domains. Central gained a shared instance lock.
- `tools/worker-runtime/pursers_worker.py`: headless API-driven worker for any
  OpenAI-compatible endpoint — config-file driven, work-dir-jailed tools, lease
  renewal, same seat/review governance as every other worker.
- `pursers-client` 0.1.0a13: version bump for artifact parity — the a12 wheel
  on PyPI predates the pinned-toolchain publish fix and can never match the
  component lock; a13 republishes identical source under the pinned toolchain.
- Wait-bridge per-seat overhead metering (bytes and estimated tokens per
  agent per day) surfaced on the Fleet Dashboard at `/api/overhead`, and a
  coordinator findings panel on board detail views.

### Fixed

- The coordinator's first live run surfaced a closed-but-unmerged commit from
  an earlier ticket; its content was already subsumed — the merge now records
  ancestry so the finding clears.

## [5.0.0a9] - 2026-08-31

This release includes `pursers-personal==5.0.0a9`, `pursers==5.0.0a9`,
`pursers-central==0.1.0a15`, and `pursers-wait-bridge==0.1.0a2`.

### Added

- `seat_admin.py`: one-command provisioning for worker and reviewer seats —
  duplicate-name guard against the live pool, membership plus reviewer-role
  runbook applied across all registry boards, `new-board` propagation, and a
  ready-to-paste config block that never prints credentials (`159c32c`).
- Fleet Dashboard board and agent drill-down: bounded per-board detail views
  with ticket expansion, per-agent seats and current claims, and a linked
  activity feed (`8b13673`).
- `docs/coordinator-design.md`: phase 0 design for the coordinator control
  seat (`93f9752`), and `docs/v4-port-audit.md`: ranked inventory of v4
  features worth porting (`22e05c1`).

### Changed

- Cache-friendly response layout: briefing, catchup, and journal envelopes now
  serialize stable-first with deterministic field ordering, so provider prompt
  caches see a stable prefix (`98094d9`, `docs/cache-friendly-prose.md`).

## [5.0.0a8] - 2026-08-31

This release includes `pursers-personal==5.0.0a8`, `pursers==5.0.0a8`,
`pursers-central==0.1.0a14`, and `pursers-client==0.1.0a12`.

### Changed

- Upgraded the MCP SDK across central, client, and personal from 2.0.0 to the
  current stable 2.1.1. Central converts intentional validation failures to
  `ToolError` at the tool boundary so safe client-visible validation details
  survive the 2.1.0 exception hardening; all suites pass with
  `MCPDeprecationWarning` promoted to an error (`51abb57`).

## [5.0.0a7] - 2026-08-31

This release includes `pursers-personal==5.0.0a7`, `pursers==5.0.0a7`,
`pursers-central==0.1.0a13`, and `pursers-client==0.1.0a11`.

### Fixed

- Personal no longer swallows central error detail: allowlisted central
  validation messages (e.g. the generated-ID required-field contract) pass
  through to the caller, while anything resembling auth, transport, hostname,
  or credential detail stays blanket-masked (`069b1e6`).
- `ticket_create` now documents the conditional contract: tickets created
  without an explicit `ticket_id` require `description`, `target_url`,
  `scope`, and `required_fields` (`e7357f0`).

### Changed

- `pursers-client` 0.1.0a11 exposes the bounded-response parameters:
  `board_snapshot(limit=, max_bytes=)` and
  `board_catchup(max_events=, max_bytes=)` (`101b3a9`).

## [5.0.0a6] - 2026-08-27

This release includes `pursers-personal==5.0.0a6`, `pursers==5.0.0a6`, and
`pursers-central==0.1.0a12`.

### Fixed

- Bounded the snapshot attached to `board_onboard` responses through the same
  `bounded_snapshot_payload` machinery as `board_snapshot`, with optional
  validated `snapshot_limit` / `snapshot_max_bytes` parameters and explicit
  truncation metadata. Previously a data-heavy board could push the onboard
  response past the ~1MB MCP frame cap even after the briefing fix (`2babe77`).

## [5.0.0a5] - 2026-08-26

This release includes `pursers-personal==5.0.0a5`, `pursers==5.0.0a5`, and
`pursers-central==0.1.0a11` (`36e0540`).

### Fixed

- Bounded briefing payloads: `open_tickets` became a compact projection with
  capped list length, and pinned digest / handoff entries carry per-entry
  content caps with explicit truncation flags (`7093565`).
- Paginated `board_catchup` with `max_events` / `max_bytes` and a monotonic
  cursor (`has_more` / `new_seq`), so a fresh cursor on a data-heavy board no
  longer streams the entire journal in one response (`7093565`).

## [5.0.0a4] - 2026-08-26

This fleet-era release includes `pursers-personal==5.0.0a4`,
`pursers==5.0.0a4`, and `pursers-central==0.1.0a10` (`36ef082`, `8572f18`).

### Added

- Added multi-board `a2a_wait` so one worker identity can wait across explicit
  board lists with per-board cursors, board-tagged events, isolated push/poll
  fallback, and lease renewal on the board holding the claim (`1044c3a`).
- Added the `project_registry` board-state format, parsed
  `project_registry_get`, and `boards="registry"` discovery for active project
  boards, plus a validating `registry_admin.py` CLI with verified readback for
  show, add, pause, activate, and remove operations (`07c2ff5`, `a4ba4d1`).
- Added the bounded, non-joining `fleet_snapshot` projection across active
  registry boards and a read-only Fleet dashboard tab for project ticket totals,
  pooled agent seats, current work, and unavailable-board warnings
  (`3a32643`, `160efb3`).

### Fixed

- Fixed Central `board_state_update` to honor each board's scrub profile, so an
  internal registry can retain machine-local absolute work directories while
  strict boards still reject them; released as `pursers-central==0.1.0a10`
  (`6b7a1cf`, `36ef082`).
- Corrected the Personal dependency pin from `pursers-central==0.1.0a9` to
  `pursers-central==0.1.0a10` and rebuilt Personal and the meta-package as a4
  after the incompatible a3 publication (`f18e380`, `8572f18`).

## [5.0.0a3] - 2026-08-26

### Withdrawn

- Withdrawn after publication: `pursers-personal==5.0.0a3` pinned
  `pursers-central==0.1.0a9`, while `pursers==5.0.0a3` pinned Central a10 and
  Personal a3, making that package set co-uninstallable. Use 5.0.0a4 instead
  (`36ef082`, `f18e380`, `8572f18`).

## [5.0.0a2] - 2026-08-25

### Added

- Added a stdio wait bridge with stable instance names, project-filtered backlog
  scans, lease heartbeats, and per-call `agent_name` identities so multiple host
  sessions can share one connector without mutating client identity state
  (`4759573`, `fe47967`, `341ca18`).
- Added MCP v2 journal-cue wakeups through `subscriptions/listen`, with refetching
  of authoritative events and automatic polling fallback when push is unavailable
  (`5b3c30d`).
- Added push/poll invariant coverage proving stable journal-only subscriptions,
  backlog-before-subscribe ordering, authoritative refetch after a cue, and
  byte-identical polling fallback when subscriptions fail (`cf71cfe`).
- Added `ticket_unclaim` so an authorized holder can return pre-submission work to
  the open queue with an auditable journal transition (`ea45542`).
- Added bounded board snapshots with explicit truncation counts and a journal
  splice watermark (`7212f88`).
- Added guarded `journal_compact` support that removes only derivable telemetry
  while retaining durable tickets, memories, agents, and consumer cursors
  (`4d23b62`).
- Added never-lose memory migration and retrieval: archived v4 content is
  backfilled intact, oversize content remains preserved, and callers can opt in
  with `include_archived` (`d93538c`, `4014412`).
- Added an in-repository dashboard UI source tree whose pinned build reproduces
  the packaged single-file MCP App (`e9772e0`).
- Added the dependency-only `pursers` meta-package to install Central, the Python
  client, Personal, and the Personal import utility together (`218862d`).
- Added a packaged `pursers-wait-bridge` entry point and dependency metadata so
  the bridge can be run directly with `uvx` (`ea16793`).

### Changed

- Renamed internal distributions, modules, entry points, resources, and imports
  from `onboard_*` / `onboard-` to `pursers_*` / `pursers-`, including the wait
  bridge client import (`19a44f8`, `22aa1a0`).
- Transitioned Central authentication to signed JWT capabilities only, with
  fail-closed RS256/JWKS verification plus issuer and audience checks; no
  legacy-token mode was ever shipped (`83ad38c`, `f0f02da`).
- Moved all six distributions to PyPI Trusted Publishing with GitHub OIDC and no
  API tokens, using the `pypi` and `pypi-bridge` environments (`67848a1`).
- Made wheel and dashboard artifacts reproducible with a pinned build toolchain,
  deterministic build epoch, byte-level hashes, and a generated component lock
  (`19a44f8`, `00dc188`, `05aec22`).
- Expanded the dashboard roster with project, current-ticket, and duplicate-name
  context, then separated live agents from stale agents using a 60-minute activity
  threshold (`978348d`, `ccbc7d0`, `8776344`, `b7be2c7`, `4031367`, `f3d7760`,
  `7d0f14d`).
- Made v4 import decisions policy-driven and surfaced validation failures without
  leaking unsafe source details (`b42e437`, `d64d533`).

### Fixed

- Fixed late-joining workers missing pre-existing open tickets by exposing current
  open work through catchup and scanning the open backlog before blocking; closed
  tickets are not resurfaced (`3cd13a4`, `f794d19`).
- Fixed archive backfill under strict scrubbing by adding an explicit internal
  profile while preserving mandatory secret redaction (`4014412`, `a7fec9b`).
- Fixed ambiguous dashboard agent rows by warning on duplicate active names and by
  moving stale identities behind the live roster (`978348d`, `4031367`).

## [5.0.0a1] - 2026-08-22

### Added

- Introduced the Personal Preview as a local board for one owner and multiple
  explicitly named agent clients (`58c14e3`).
- Added the initial Today, Work, Agents, and Activity dashboard as a read-only MCP
  App, while keeping ticket, review, memory, state, and handoff mutations in agent
  chat (`58c14e3`).
- Published the preview with no supported host claim (`supportedHosts=[]`; the
  embedded package policy renders this as `supported_hosts=[]`) until a packaged
  candidate passes the live host release gate (`58c14e3`).
