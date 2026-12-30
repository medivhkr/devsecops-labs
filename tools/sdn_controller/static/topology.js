const { nodes, links } = JSON.parse(document.getElementById("graph").textContent);
const map = document.getElementById("map");
const info = document.getElementById("info");
const near = name => links.flatMap(([a, b]) => a[0] === name ? [[a[1], ...b]] : b[0] === name ? [[b[1], ...a]] : []);
const node = name => nodes.find(item => item.name === name);
const shown = ([key, value]) => value && !["globalCredentialId", "id", "hostname", "hostName"].includes(key);

function draw(tag, parent, attributes, text = "") {
  const element = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [key, value] of Object.entries(attributes)) element.setAttribute(key, value);
  element.textContent = text;
  return parent.appendChild(element);
}

function add(tag, parent, text = "") {
  const element = document.createElement(tag);
  element.textContent = text;
  return parent.appendChild(element);
}

function move(item, x, y) {
  Object.assign(item, { x, y });
  item.shape.setAttribute("transform", `translate(${x} ${y})`);
  for (const { line, ends } of lines) {
    if (ends[0] === item) { line.setAttribute("x1", x); line.setAttribute("y1", y); }
    if (ends[1] === item) { line.setAttribute("x2", x); line.setAttribute("y2", y); }
  }
}

function show(item) {
  for (const other of nodes) other.shape.classList.toggle("on", other === item);
  info.replaceChildren();
  add("h1", info, item.name);
  const facts = add("table", info);
  facts.className = "facts";
  for (const [key, value] of Object.entries(item.data).filter(shown)) {
    const row = add("tr", facts);
    add("th", row, key);
    add("td", row, value);
  }
  add("h2", info, "Connected Devices");
  const list = add("table", info);
  for (const [local, name, port] of near(item.name)) {
    const row = add("tr", list);
    for (const value of [local, name, port]) add("td", row, value);
  }
}

const lines = links.map(ends => ({ line: draw("line", map, {}), ends: ends.map(end => node(end[0])) }));
const rows = [[], [], [], []];
for (const item of nodes) {
  const edge = near(item.name).some(link => node(link[1]).kind === "router");
  rows[item.kind === "router" ? 0 : item.kind !== "switch" ? 3 : edge ? 1 : 2].push(item);
  item.shape = draw("g", map, {});
  draw("circle", item.shape, { r: 34 });
  draw("use", item.shape, { href: "#" + item.kind, x: -24, y: -24, width: 48, height: 48 });
  draw("text", item.shape, { y: 44 }, item.name);
  draw("text", item.shape, { y: 60 }, item.address);
  item.shape.addEventListener("pointerdown", event => {
    item.shape.setPointerCapture(event.pointerId);
    show(item);
  });
  item.shape.addEventListener("pointermove", event => {
    if (!item.shape.hasPointerCapture(event.pointerId)) return;
    const point = new DOMPoint(event.clientX, event.clientY).matrixTransform(map.getScreenCTM().inverse());
    move(item, point.x, point.y);
  });
}
rows.forEach((row, level) => {
  if (level === 3) row.sort((a, b) => node(near(a.name)[0][1]).x - node(near(b.name)[0][1]).x);
  row.forEach((item, index) => move(item, 900 * (index + 0.5) / row.length, 40 + 145 * level + (level === 3) * (index % 2) * 45));
});
