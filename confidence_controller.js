"use strict";
// Key-free reference for hosts. No network, answer keys, or score writes.
const CONFIDENCE = ["Sure", "Unsure", "Guess"];
function requireValid(ok, msg) { if (!ok) throw new Error(msg); }
function createController(block, prefix = []) {
  requireValid(block && typeof block.block_id === "string" &&
    Array.isArray(block.items) && block.items.length >= 1 && block.items.length <= 25,
    "invalid block");
  const ids = new Set();
  const items = block.items.map(row => {
    const c = row.card;
    requireValid(c && typeof c.item_id === "string" && !ids.has(c.item_id), "invalid item identity");
    ids.add(c.item_id);
    requireValid(Array.isArray(c.options) &&
      ((c.format === "mc" && c.options.length === 4) ||
       (c.format === "sata" && c.options.length >= 2 && c.options.length <= 16)),
      "invalid options");
    return {id:c.item_id, mode:c.format,
      letters:c.options.map((_, i) => String.fromCharCode(65+i))};
  });
  const blockId = block.block_id;
  const copy = rows => rows.map(r => ({id:r.id,answers:r.answers.slice(),confidence:r.confidence}));
  const validSelection = (item, answers) =>
    !!item && Array.isArray(answers) && answers.length > 0 &&
    (item.mode !== "mc" || answers.length === 1) &&
    new Set(answers).size === answers.length &&
    answers.every(a => item.letters.includes(a));
  requireValid(Array.isArray(prefix) && prefix.length <= items.length, "invalid prefix");
  let rows = prefix.map((r,i) => {
    requireValid(r && Object.keys(r).sort().join(",")==="answers,confidence,id" &&
      r.id===items[i].id && validSelection(items[i],r.answers) &&
      CONFIDENCE.includes(r.confidence), "invalid ordered prefix");
    return {id:r.id,answers:r.answers.slice().sort(),confidence:r.confidence};
  });
  let selected = [];
  const current = () => items[rows.length];
  function view() {
    const q = current();
    return {index:rows.length,total:items.length,id:q ? q.id : null,
      selected:selected.slice(),confidenceEnabled:validSelection(q,selected),
      complete:!q};
  }
  function select(id, letter) {
    const q=current();
    if (!q || q.id!==id || !q.letters.includes(letter)) return {accepted:false,state:view()};
    selected=q.mode==="mc" ? [letter] :
      selected.includes(letter) ? selected.filter(x=>x!==letter) : [...selected,letter];
    return {accepted:true,state:view()};
  }
  function receipt() { return {block_id:blockId,responses:copy(rows)}; }
  function commit(id, confidence) {
    const q=current();
    if (!q || q.id!==id || !validSelection(q,selected) || !CONFIDENCE.includes(confidence))
      return {accepted:false,state:view(),submit:null};
    rows.push({id:q.id,answers:selected.slice().sort(),confidence});
    selected=[];
    // Return submission payload only on transition to completion. Never
    // auto-resend after restoration, or claim that the host saved it.
    return {accepted:true,state:view(),submit:current()?null:receipt()};
  }
  return {view,select,commit,receipt};
}
module.exports = {createController};
