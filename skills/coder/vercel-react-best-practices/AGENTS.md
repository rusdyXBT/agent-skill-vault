# React Best Practices

**Version 1.0.0** — Vercel Engineering, January 2026

For agents/LLMs maintaining, generating, or refactoring React and Next.js code. 70 rules, 8 categories, ordered by impact: waterfalls and bundle first, micro-optimizations last. Each rule names its file in `rules/` with full explanation and incorrect/correct examples — open it before applying a rule you are unsure how to implement.

With React Compiler enabled, memoization, static-JSX hoisting, and dependency tracking are automatic, so manual `memo()`/`useMemo()`/hoisting (5.6, 5.9, 6.3) is unnecessary. Functional `setState` (5.11) still matters for correctness.

## 1. Eliminating Waterfalls — CRITICAL

Waterfalls are the #1 performance killer: each sequential `await` adds full network latency.

- **1.1 Check cheap conditions before async flags** (HIGH, `rules/async-cheap-condition-before-await.md`): evaluate a cheap synchronous guard before `await`-ing a flag/remote value it is ANDed with. Keep original order if the guard is expensive, depends on the flag, or side-effect order must be fixed.
- **1.2 Defer await until needed** (HIGH, `rules/async-defer-await.md`): move `await` into the branch that uses the result; early-return (e.g. not-found) before fetching what later checks need.
- **1.3 Dependency-based parallelization** (CRITICAL, 2–10×, `rules/async-dependencies.md`): with partial dependencies use `better-all`, or create all promises first (chaining dependents with `.then`) and `Promise.all()` at the end, so independent work never waits.
- **1.4 Prevent waterfall chains in API routes** (CRITICAL, 2–10×, `rules/async-api-routes.md`): in API routes and Server Actions start independent operations immediately as promises; await only when a result is needed.
- **1.5 `Promise.all()` for independent operations** (CRITICAL, 2–10×, `rules/async-parallel.md`): no interdependencies → run concurrently, one round trip instead of N.
- **1.6 Strategic Suspense boundaries** (HIGH, `rules/async-suspense-boundaries.md`): render the wrapper immediately, stream data inside `<Suspense>` (share one promise via `use()` if needed). Skip for layout-critical or SEO-critical above-the-fold data, tiny queries, or when layout shift matters more.

## 2. Bundle Size Optimization — CRITICAL

Smaller bundles improve TTI/LCP. A `typeof window !== 'undefined'` check keeps client-only imports/preloads out of the SSR bundle.

- **2.1 Avoid barrel file imports** (CRITICAL, `rules/bundle-barrel-imports.md`): barrels can re-export up to 10,000 modules, costing 200–800ms per import; tree-shaking doesn't help for external libraries, and bundling them slows builds. Next.js 13.5+: keep standard imports, rely on `optimizePackageImports` (preserves types/autocomplete). Elsewhere import from source paths — but some libraries (notably `lucide-react`) ship no types for deep paths, causing implicit-`any` under `strict`. Affected: `lucide-react`, `@mui/material`, `@mui/icons-material`, `@tabler/icons-react`, `react-icons`, `@headlessui/react`, `@radix-ui/react-*`, `lodash`, `ramda`, `date-fns`, `rxjs`, `react-use`. Gains: 15–70% faster dev boot, 28% builds, 40% cold starts.
- **2.2 Conditional module loading** (HIGH, `rules/bundle-conditional.md`): `import()` large data/modules only when the feature is activated.
- **2.3 Defer non-critical third-party libraries** (MEDIUM, `rules/bundle-defer-third-party.md`): load analytics/logging/error tracking after hydration via `next/dynamic` with `ssr: false`.
- **2.4 Dynamic imports for heavy components** (CRITICAL, `rules/bundle-dynamic-imports.md`): lazy-load large components not needed on initial render (e.g. Monaco, ~300KB) with `next/dynamic`.
- **2.5 Prefer statically analyzable paths** (HIGH, `rules/bundle-analyzable-paths.md`): dynamic import/`fs` paths force broad file inclusion — larger bundles, slower builds, worse cold starts, wider Next.js file tracing. Use an explicit map of `() => import('./literal')` thunks and literal final paths.
- **2.6 Preload based on user intent** (MEDIUM, `rules/bundle-preload.md`): preload heavy bundles on hover/focus, or when a feature flag enables them, to cut perceived latency.

## 3. Server-Side Performance — HIGH

- **3.1 Authenticate Server Actions like API routes** (CRITICAL, `rules/server-auth-actions.md`): `"use server"` functions are public endpoints. Verify authentication *and* authorization inside each action — never rely only on middleware, layout guards, or page checks — and validate input (e.g. zod) before mutating.
- **3.2 Avoid duplicate serialization in RSC props** (LOW, `rules/server-dedup-props.md`): serialization dedupes by reference, not value: `usernames` plus `usernames.toSorted()` sends primitives twice (object arrays duplicate only structure). Send once, transform in the client — unless expensive or the original is unneeded there.
- **3.3 Avoid shared module state for request data** (HIGH, `rules/server-no-shared-module-state.md`): module scope is process-wide; mutable module variables leak data across concurrent renders. Keep request data in props. Exceptions: immutable config, keyed cross-request caches, singletons with no user data.
- **3.4 Cross-request LRU caching** (HIGH, `rules/server-cache-lru.md`): `React.cache()` is per-request only; use a bounded LRU cache with TTL across sequential requests. Best with Vercel Fluid Compute (shared instance); in traditional serverless consider Redis for cross-process caching.
- **3.5 Hoist static I/O to module level** (HIGH, `rules/server-hoist-static-io.md`): load fonts/logos/config/templates once at module import, not per request. Not for user-varying, runtime-changing (TTL cache instead), huge, or sensitive assets.
- **3.6 Minimize serialization at RSC boundaries** (HIGH, `rules/server-serialization.md`): every prop crossing to a client component is serialized into the HTML/RSC payload. Pass only the fields the client uses, not whole objects.
- **3.7 Parallel data fetching with component composition** (CRITICAL, `rules/server-parallel-fetching.md`): a parent awaiting data blocks siblings rendered after it. Split fetching into sibling components (or pass `children` through a layout) so fetches start simultaneously.
- **3.8 Parallel nested data fetching** (CRITICAL, `rules/server-parallel-nested-fetching.md`): chain each item's dependent fetch inside its own promise — `ids.map(id => getChat(id).then(c => getUser(c.author)))` — so one slow item doesn't block nested fetches for the rest.
- **3.9 Per-request deduplication with `React.cache()`** (MEDIUM, `rules/server-cache-react.md`): dedupe auth checks, DB queries, heavy computation, and fs work within a request. Arguments compare by `Object.is`, so inline object arguments always miss — pass primitives or the same reference. Next.js `fetch` is already memoized per request; `React.cache()` is for non-`fetch` work.
- **3.10 Use `after()` for non-blocking operations** (MEDIUM, `rules/server-after-nonblocking.md`): logging/analytics/notifications/invalidation/cleanup go in `after()` (`next/server`), not blocking the response. Runs even on failure/redirect; works in actions, route handlers, and server components.

## 4. Client-Side Data Fetching — MEDIUM-HIGH

- **4.1 Deduplicate global event listeners** (LOW, `rules/client-event-listeners.md`): N hook instances should share one listener — register callbacks in a module-level `Map` and attach the listener once via `useSWRSubscription()`.
- **4.2 Passive event listeners for scrolling** (MEDIUM, `rules/client-passive-event-listeners.md`): add `{ passive: true }` to `touchstart`/`wheel` listeners so browsers don't wait to check for `preventDefault()`. Don't use passive when the handler needs `preventDefault()` (custom swipe/zoom).
- **4.3 Use SWR for automatic deduplication** (MEDIUM-HIGH, `rules/client-swr-dedup.md`): SWR dedupes, caches, and revalidates requests across component instances; use an immutable variant for static data and `useSWRMutation` for mutations.
- **4.4 Version and minimize localStorage data** (MEDIUM, `rules/client-localstorage-schema.md`): version keys (`userConfig:v2`), store only needed fields (never tokens/PII), migrate explicitly, always try-catch `getItem`/`setItem` (throw in private browsing, quota, disabled storage).

## 5. Re-render Optimization — MEDIUM

- **5.1 Calculate derived state during rendering** (MEDIUM, `rules/rerender-derived-state-no-effect.md`): if a value derives from props/state, compute it in render — no extra state, no effect syncing it. Prefer derived values or keyed resets over setting state in effects on prop changes.
- **5.2 Defer state reads to usage point** (MEDIUM, `rules/rerender-defer-reads.md`): don't subscribe to `searchParams`/localStorage if only read inside callbacks; read on demand (e.g. `new URLSearchParams(window.location.search)` in the handler).
- **5.3 No `useMemo` for simple primitive expressions** (LOW-MEDIUM, `rules/rerender-simple-expression-in-memo.md`): hook + dependency comparison costs more than a few logical/arithmetic operators returning a boolean/number/string.
- **5.4 Don't define components inside components** (HIGH, `rules/rerender-no-inline-components.md`): inner components are new types each render and remount — state/DOM lost, effects re-run, focus/scroll reset. Define at module level, pass props.
- **5.5 Hoist default non-primitive props of memoized components** (MEDIUM, `rules/rerender-memo-with-default-value.md`): a default `() => {}`, `[]`, or `{}` is a new reference each render and breaks `memo()`; extract it to a module constant (e.g. `NOOP`).
- **5.6 Extract to memoized components** (MEDIUM, `rules/rerender-memo.md`): put expensive work in a memoized child so the parent can early-return (e.g. loading skeleton) before computing it.
- **5.7 Narrow effect dependencies** (LOW, `rules/rerender-dependencies.md`): depend on primitives (`user.id`, not `user`) and on derived booleans (`isMobile`, not `width`) so effects re-run only on meaningful change.
- **5.8 Put interaction logic in event handlers** (MEDIUM, `rules/rerender-move-effect-to-event.md`): a side effect triggered by submit/click/drag belongs in that handler, not modeled as state + effect, which re-runs on unrelated changes and can duplicate the action.
- **5.9 Split combined hook computations** (MEDIUM, `rules/rerender-split-combined-hooks.md`): independent tasks with different dependencies get separate `useMemo`/`useEffect` hooks, so changing one input doesn't recompute the others.
- **5.10 Subscribe to derived state** (MEDIUM, `rules/rerender-derived-state.md`): subscribe to a derived boolean (e.g. `useMediaQuery('(max-width: 767px)')`) instead of a continuous value (window width) to re-render only on transitions.
- **5.11 Use functional `setState` updates** (MEDIUM, `rules/rerender-functional-setstate.md`): `setItems(curr => ...)` when next state depends on current — stable callbacks, no stale closures. Direct updates fine for static/prop-derived values.
- **5.12 Use lazy state initialization** (MEDIUM, `rules/rerender-lazy-state-init.md`): pass a function to `useState` for expensive initial values (storage parsing, index building, DOM reads, heavy transforms); the plain form re-runs every render. Unnecessary for cheap primitives/literals.
- **5.13 Use transitions for non-urgent updates** (MEDIUM, `rules/rerender-transitions.md`): wrap frequent non-urgent updates (e.g. scroll position) in `startTransition` to keep the UI responsive.
- **5.14 Use `useDeferredValue` for expensive derived renders** (MEDIUM, `rules/rerender-use-deferred-value.md`): defer the value driving filtering/search/charts; `useMemo` the expensive work on the deferred value, optionally dim stale results.
- **5.15 Use `useRef` for transient values** (MEDIUM, `rules/rerender-use-ref-transient-values.md`): frequently changing values that don't need re-renders (mouse tracking, intervals, flags) go in refs, updating the DOM node directly.

## 6. Rendering Performance — MEDIUM

- **6.1 Animate SVG wrapper, not the SVG element** (LOW, `rules/rendering-animate-svg-wrapper.md`): many browsers don't hardware-accelerate CSS animation on SVG elements; wrap in a `<div>` and animate that (all transforms/transitions).
- **6.2 CSS `content-visibility` for long lists** (HIGH, `rules/rendering-content-visibility.md`): `content-visibility: auto` with `contain-intrinsic-size` skips layout/paint for off-screen items (~10× faster initial render at 1000 items).
- **6.3 Hoist static JSX elements** (LOW, `rules/rendering-hoist-jsx.md`): extract static JSX (especially large SVGs/skeletons) outside components so it isn't recreated per render.
- **6.4 Optimize SVG precision** (LOW, `rules/rendering-svg-precision.md`): ~1 decimal place is usually enough; automate with `npx svgo --precision=1 --multipass`.
- **6.5 Prevent hydration mismatch without flickering** (MEDIUM, `rules/rendering-hydration-no-flicker.md`): reading localStorage in render breaks SSR; in an effect it flashes the default (theme/prefs/auth). Inject a synchronous inline script that sets the DOM before hydration.
- **6.6 Suppress expected hydration mismatches** (LOW-MEDIUM, `rules/rendering-hydration-suppress-warning.md`): `suppressHydrationWarning` only for values intentionally different on server vs client (dates, random IDs, locale formatting) — never to hide real bugs, and don't overuse it.
- **6.7 Use `Activity` for show/hide** (MEDIUM, `rules/rendering-activity.md`): `<Activity mode="visible|hidden">` preserves state/DOM of expensive components that toggle frequently, avoiding re-renders and state loss.
- **6.8 Use `defer` or `async` on script tags** (HIGH, `rules/rendering-script-defer-async.md`): plain scripts block HTML parsing. `defer` for DOM/script-dependent code (ordered), `async` for independent scripts like analytics. In Next.js prefer `next/script` with `strategy` (`afterInteractive`, `beforeInteractive`).
- **6.9 Use explicit conditional rendering** (LOW, `rules/rendering-conditional-render.md`): use a ternary, not `&&`, when the condition can be `0` or `NaN`, which React renders as text.
- **6.10 Use React DOM resource hints** (HIGH, `rules/rendering-resource-hints.md`): `react-dom`: `prefetchDNS` (later domains), `preconnect` (immediate APIs/CDNs), `preload` (critical resources), `preloadModule` (likely next navigation), `preinit`/`preinitModule` (must execute early).
- **6.11 Use `useTransition` over manual loading states** (LOW, `rules/rendering-usetransition-loading.md`): built-in `isPending` replaces manual `setIsLoading` bookkeeping, resets correctly on errors, and new transitions interrupt pending ones.

## 7. JavaScript Performance — LOW-MEDIUM

- **7.1 Avoid layout thrashing** (MEDIUM, `rules/js-batch-dom-css.md`): interleaving style writes with layout reads (`offsetWidth`, `getBoundingClientRect()`) forces reflow each time. Batch writes, read once; prefer CSS classes.
- **7.2 Build index maps for repeated lookups** (LOW-MEDIUM, `rules/js-index-maps.md`): repeated `.find()` by key → build a `Map` once (1000 orders × 1000 users: 1M ops → 2K).
- **7.3 Cache property access in loops** (LOW-MEDIUM, `rules/js-cache-property-access.md`): hoist deep property chains and `arr.length` out of hot loops.
- **7.4 Cache repeated function calls** (MEDIUM, `rules/js-cache-function-results.md`): module-level `Map` cache for pure functions called repeatedly with same inputs (single-value variant for booleans, invalidate on change). Works outside components too.
- **7.5 Cache Storage API calls** (LOW-MEDIUM, `rules/js-cache-storage.md`): storage/cookie reads are synchronous and expensive — cache in a Map, sync on writes, invalidate on `storage`/`visibilitychange` if externally changeable.
- **7.6 Combine multiple array iterations** (LOW-MEDIUM, `rules/js-combine-iterations.md`): several `.filter()`/`.map()` passes → one loop.
- **7.7 Defer non-critical work with `requestIdleCallback`** (MEDIUM, `rules/js-request-idle-callback.md`): analytics/persistence/prefetch/non-urgent transforms in idle time; `{ timeout }` for must-fire work, chunk to idle deadlines (<50ms), `setTimeout` fallback. Not for immediate/time-sensitive work.
- **7.8 Early length check for array comparisons** (MEDIUM-HIGH, `rules/js-length-check-first.md`): differing lengths can't be equal — check before sorting/joining/deep-comparing; then compare with `toSorted()` and early exit, without mutating or building joined strings.
- **7.9 Early return from functions** (LOW-MEDIUM, `rules/js-early-exit.md`): return as soon as the result is determined instead of scanning everything.
- **7.10 Hoist RegExp creation** (LOW-MEDIUM, `rules/js-hoist-regexp.md`): static patterns to module scope; query-dependent patterns memoized with the query escaped. Beware: `/g` regexes carry mutable `lastIndex`, so a shared one alternates `test()` results.
- **7.11 Use `flatMap` to map and filter in one pass** (LOW-MEDIUM, `rules/js-flatmap-filter.md`): replaces `.map(...).filter(Boolean)` and its intermediate array.
- **7.12 Use a loop for min/max instead of sort** (LOW, `rules/js-min-max-loop.md`): single O(n) pass, no copying/sorting. `Math.min(...arr)` only for small arrays — spread can throw on very large ones (~124k in Chrome 143, ~638k in Safari 18).
- **7.13 Use Set/Map for O(1) lookups** (LOW-MEDIUM, `rules/js-set-map-lookups.md`): convert arrays to `Set` for repeated membership checks instead of `.includes()`.
- **7.14 Use `toSorted()` instead of `sort()`** (MEDIUM-HIGH, `rules/js-tosorted-immutable.md`): `sort()` mutates props/state, breaking immutability. Use `toSorted`/`toReversed`/`toSpliced`/`with` (Chrome 110+, Safari 16+, Firefox 115+, Node 20+; fallback `[...items].sort(...)`).

## 8. Advanced Patterns — LOW

- **8.1 Don't put Effect Events in dependency arrays** (LOW, `rules/advanced-effect-event-deps.md`): `useEffectEvent` results intentionally change identity every render; including one re-runs the effect every render and trips the hooks lint rule. Depend on the reactive values and call the Effect Event inside.
- **8.2 Initialize the app once, not per mount** (LOW-MEDIUM, `rules/advanced-init-once.md`): app-wide init in a component's `useEffect([])` re-runs on remount (and twice in dev). Use a module-level guard or top-level init in the entry module.
- **8.3 Store event handlers in refs / stable subscriptions** (LOW, `rules/advanced-event-handler-refs.md`): effects that shouldn't re-subscribe on callback changes should call the handler through `useEffectEvent`, giving a stable subscription that always invokes the latest handler.
- **8.4 `useEffectEvent` for stable callback refs** (LOW, `rules/advanced-use-latest.md`): access the latest callback/value inside an effect without adding it to dependencies — no effect re-runs, no stale closures.

## References

- https://react.dev · https://nextjs.org · https://swr.vercel.app
- https://github.com/shuding/better-all · https://github.com/isaacs/node-lru-cache
- https://vercel.com/blog/how-we-optimized-package-imports-in-next-js
- https://vercel.com/blog/how-we-made-the-vercel-dashboard-twice-as-fast

## Detail Files

Full text with incorrect/correct examples: `rules/`, one file per rule, named inline above. Open it with `muse.read` before implementing against a rule or when a caveat is unclear. Prefixes: `async-` §1, `bundle-` §2, `server-` §3, `client-` §4, `rerender-` §5, `rendering-` §6, `js-` §7, `advanced-` §8. `rules/_sections.md`: section titles/impacts/descriptions. `rules/_template.md`: new-rule template. `SKILL.md`: skill entry point, same priorities + quick-reference index. `README.md`: upstream repo structure/build (`pnpm build` regenerates the compiled guide from `rules/`).
