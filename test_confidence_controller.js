"use strict";
const assert = require("assert").strict;
const {createController} = require("./confidence_controller");
const makeBlock = n => ({block_id:"synthetic",items:Array.from({length:n},(_,i)=>({
  card:{item_id:"q"+i,format:i===1?"sata":"mc",options:[{},{},{},{}]}}))});
let tests=0;
function test(name,fn){fn();tests++;console.log("PASS "+name);}
test("selection enables all confidence and invalid action cannot commit",()=>{
 const s=createController(makeBlock(2));
 assert.equal(s.view().confidenceEnabled,false);
 assert.equal(s.commit("q0","Sure").accepted,false);
 s.select("q0","A"); assert.equal(s.view().confidenceEnabled,true);
 s.select("q0","D"); assert.deepEqual(s.view().selected,["D"]);
 assert.equal(s.commit("q0","Unknown").accepted,false);
 assert.deepEqual(s.commit("q0","Sure").submit,null);
 assert.equal(s.view().confidenceEnabled,false);
 assert.deepEqual(s.receipt().responses[0].answers,["D"]);
});
test("multiple response toggles and stale events cannot advance next question",()=>{
 const s=createController(makeBlock(2));
 s.select("q0","B");s.commit("q0","Unsure");
 assert.equal(s.commit("q0","Sure").accepted,false);
 assert.equal(s.select("q0","A").accepted,false);
 s.select("q1","C");s.select("q1","A");s.select("q1","A");
 assert.deepEqual(s.view().selected,["C"]);
 s.select("q1","C");assert.equal(s.view().confidenceEnabled,false);
 s.select("q1","D");s.select("q1","A");
 const last=s.commit("q1","Guess");assert.equal(last.state.complete,true);
 assert.deepEqual(last.submit.responses[1].answers,["A","D"]);
 assert.equal(s.commit("q1","Sure").submit,null);
});
test("1, 5, 10, 25 questions send one complete receipt including last",()=>{
 for(const n of [1,5,10,25]){
   const s=createController(makeBlock(n));let sends=0;
   for(let i=0;i<n;i++){
     s.select("q"+i,"B");
     const r=s.commit("q"+i,"Sure");
     if(r.submit){sends++;assert.equal(r.submit.responses.length,n);
       assert.equal(r.submit.responses[n-1].id,"q"+(n-1));}
   }
   assert.equal(sends,1);
 }
});
test("checkpoint recovery preserves prefix and never automatically resends",()=>{
 const b=makeBlock(2),s=createController(b);
 s.select("q0","C");s.commit("q0","Unsure");
 const prefix=s.receipt().responses;
 const t=createController(b,prefix);assert.equal(t.view().id,"q1");
 assert.deepEqual(t.receipt().responses,prefix);
 t.select("q1","A");const final=t.commit("q1","Sure").submit;
 const u=createController(b,final.responses);
 assert.equal(u.view().complete,true);assert.equal(u.commit("q1","Sure").submit,null);
 assert.deepEqual(u.receipt(),final);
});
test("invalid and reordered receipt prefixes rejected",()=>{
 const b=makeBlock(2);
 for(const r of [{id:"q1",answers:["A"],confidence:"Sure"},
  {id:"q0",answers:["A","B"],confidence:"Sure"},{id:"q0",answers:["Z"],confidence:"Sure"},
  {id:"q0",answers:["A"],confidence:"maybe"},{id:"q0",answers:["A"],confidence:"Sure",result:"correct"}])
   assert.throws(()=>createController(b,[r]));
});
test("snapshots and receipts do not mutate controller",()=>{
 const s=createController(makeBlock(1));s.select("q0","A");
 s.view().selected.push("B");
 const r=s.commit("q0","Sure").submit;r.responses[0].answers.push("C");
 assert.deepEqual(s.receipt().responses[0].answers,["A"]);
});
console.log("CONFIDENCE_REFERENCE_TESTS_PASSED "+tests);
