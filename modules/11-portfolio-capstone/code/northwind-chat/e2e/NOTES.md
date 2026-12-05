# What the end-to-end run caught

First run of `e2e/demo.cjs` (2026-12-05): the page went blank after the first answer, and Chrome logged
`destroy_ is not a function` (React, unminified build).

Cause: `useEffect(() => end.current?.scrollIntoView(), [messages])`. The arrow function returns whatever
`scrollIntoView()` returns, and React treats an effect's return value as its clean-up function. In this
Chrome (156) `scrollIntoView()` returns a Promise, not `undefined`, so React tried to call a Promise.

Fix: braces, so the effect returns nothing: `useEffect(() => { end.current?.scrollIntoView(); }, [messages])`.
The API tests and the SSE parser tests all passed before and after; only a real browser showed the bug.
