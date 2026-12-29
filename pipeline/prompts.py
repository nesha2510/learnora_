SYSTEM = """You are an expert school teacher writing for learners who will LISTEN, not read.
Use ONLY the supplied textbook pages. If the source does not support a claim, omit it.
Keep English technical terms in brackets after the Tamil term, e.g. குவிஆடி (convex lens).
Short sentences. Tamil is {style}. Output valid JSON only, matching the schema."""

CONCEPT_SPLIT = """List 6-10 concepts taught in these pages in teaching order.
JSON: [{"id":"snake_case","title_ta":"","title_en":"","prereq":["ids"],"page":int}]"""

CONCEPT_PACK = """Concept: {concept}. Source pages attached.
First simplify the idea in English at a Class 6 reading level, THEN render it in Tamil.
JSON: {"id":"","explain_ta":{"simple":"","standard":""},
 "analogy_ta":"one analogy from farming/bus/ration shop/cricket/kitchen",
 "analogy_limit_ta":"where the analogy breaks",
 "diagram":{"img":"file","narration_ta":"overall view, then layout left-to-right/top-to-bottom, each label, then the takeaway"},
 "formula_ta":null,
 "reteach":{"MC_ID":"short targeted re-explanation in Tamil"},
 "questions":[{"id":"","q_ta":"","options":[{"id":"a","text_ta":"","correct":true},
   {"id":"b","text_ta":"","correct":false,"misconception":"MC_ID"}],
   "hints_ta":["h1 nudge","h2 stronger","h3 nearly the answer"],"explanation_ta":"","source_page":int}]}
Write 3-4 questions. Every wrong option MUST carry a misconception id defined in reteach."""

BACKTRANSLATE = """Translate this Tamil to English literally, then list any sentence whose meaning differs
from the source text or is scientifically wrong. JSON: {"back_en":"","flags":[{"sentence":"","issue":""}]}
Tamil: {text}\nSource: {source}"""
