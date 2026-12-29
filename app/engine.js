// Learnora adaptive engine: rule-based, no ML, runs offline.
(function (root) {
  const MASTERED = 0.8;
  function create(pack, saved) {
    const s = saved || { mastery: {}, missed: [], log: [] };
    const byId = Object.fromEntries(pack.concepts.map(c => [c.id, c]));
    const m = id => s.mastery[id] || 0;
    const clamp = x => Math.max(0, Math.min(1, x));
    return {
      state: s,
      // next concept: unmastered, prerequisites above 0.5 (or none unmet -> earliest prereq)
      nextConcept() {
        for (const c of pack.concepts) {
          if (m(c.id) >= MASTERED) continue;
          const weak = c.prereq.find(p => m(p) < 0.5);
          return weak ? byId[weak] : c;
        }
        return null;
      },
      nextQuestion(c) {
        const asked = s.log.filter(l => l.concept === c.id).map(l => l.q);
        const fresh = c.questions.find(q => !asked.includes(q.id));
        if (fresh) return fresh;
        const last = asked[asked.length - 1];
        return c.questions.find(q => s.missed.includes(q.id) && q.id !== last) || c.questions[asked.length % c.questions.length];
      },
      answer(c, q, optId, hintsUsed) {
        const opt = q.options.find(o => o.id === optId);
        const delta = opt.correct ? (hintsUsed ? 0.15 : 0.3) : -0.1;
        s.mastery[c.id] = clamp(m(c.id) + delta);
        s.log.push({ t: Date.now(), concept: c.id, q: q.id, opt: optId, ok: opt.correct, hints: hintsUsed, mc: opt.misconception || null });
        if (!opt.correct) s.missed.push(q.id);
        else s.missed = s.missed.filter(x => x !== q.id);
        return { correct: opt.correct, reteach: opt.misconception ? c.reteach[opt.misconception] : null, mastery: s.mastery[c.id] };
      },
      progress: () => ({ mastery: s.mastery, misconceptions: s.log.filter(l => l.mc).map(l => l.mc) }),
    };
  }
  const api = { create, MASTERED };
  if (typeof module !== "undefined") module.exports = api; else root.Engine = api;
})(this);
