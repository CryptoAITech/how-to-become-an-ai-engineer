import assert from "node:assert/strict";
import { test } from "node:test";
import { parseEvent, readEvents } from "./sse.js";

test("parses one event", () => {
  assert.deepEqual(parseEvent('event: token\ndata: " minutes"'), { event: "token", data: " minutes" });
});

test("joins events split across network chunks", async () => {
  const chunks = ['event: sources\ndata: ["a"]\n\nevent: tok', 'en\ndata: "Hi"\r\n\r\nevent: done\ndata: {"cost_usd": 0}\n\n'];
  const body = new ReadableStream({ start(c) { chunks.forEach((x) => c.enqueue(new TextEncoder().encode(x))); c.close(); } });
  const got = [];
  for await (const e of readEvents(body)) got.push(e.event);
  assert.deepEqual(got, ["sources", "token", "done"]);
});
