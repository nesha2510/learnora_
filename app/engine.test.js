const E = require("./engine"), pack = require("../content/pack.json"), assert = require("assert");
const e = E.create(pack);
let c = e.nextConcept(); assert.equal(c.id, "eye_lens");
let r = e.answer(c, c.questions[0], "b", 0);
assert(!r.correct && r.reteach && e.state.mastery.eye_lens === 0);
r = e.answer(c, c.questions[0], "a", 1); assert(r.correct && r.mastery === 0.15);
for (let i = 0; i < 3; i++) e.answer(c, c.questions[0], "a", 0);
assert.equal(e.nextConcept().id, "accommodation");
console.log("engine tests passed");
