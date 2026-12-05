// Read Server-Sent Events from a fetch() response.
// The browser's EventSource can't send an Authorization header, so we read the stream ourselves.
export async function* readEvents(body) {
  const reader = body.pipeThrough(new TextDecoderStream()).getReader();
  let buf = "";
  for (;;) {
    const { value, done } = await reader.read();
    if (done) return;
    buf += value.replaceAll("\r\n", "\n");
    let end;
    while ((end = buf.indexOf("\n\n")) >= 0) {   // a blank line ends one event
      yield parseEvent(buf.slice(0, end));
      buf = buf.slice(end + 2);
    }
  }
}

export function parseEvent(block) {
  let event = "message";
  const data = [];
  for (const line of block.split("\n")) {
    if (line.startsWith("event:")) event = line.slice(6).trim();
    else if (line.startsWith("data:")) data.push(line.slice(5).replace(/^ /, ""));
  }
  return { event, data: JSON.parse(data.join("\n")) };
}
