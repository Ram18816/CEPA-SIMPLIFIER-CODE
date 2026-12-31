# 27 December 2026 (C) delta, Level 1: mod_TRM, mod_TEPM, mod_TRTO1 reworded

Source: build/i18n/_delta_dec27c.json ("ui"). Overwrote only these three keys in ar, hi, te, ta, ml, kn .json
(diff against the previous files: 3 changed lines per file, nothing else).

Approach, all languages:
- The old "after a {m}-year wait, ... over {n} years" structure is gone. {n} now comes with an explicit "in total"
  word (إجمالاً / कुल / మొత్తం / மொத்தம் / ആകെ / ಒಟ್ಟು), and "no cut in the first {m} years" is a separate
  clause after it, so {m} reads as part of {n}, not added to it.
- mod_TRM keeps the "cut by {p}%" wording of mod_TR. "In yearly steps" uses the phasing word of mod_TEP/mod_TEPM
  plus "yearly". mod_TEPM keeps the "phased to 0%" wording of mod_TEP.
- mod_TRTO1 keeps the "cut to {p}%" wording of mod_TRTO and adds "at most" (كحد أقصى / अधिकतम / గరిష్ఠంగా / அதிகபட்சம் /
  പരമാവധി / ಗರಿಷ್ಠ).
- Placeholders {p} {n} {m} are unchanged. 0% is kept.
- Automatic check: `python3 build/i18n/check_translations.py <lang>` gives 0 problems for all six.

## ar
| Key | Translation | Back-translation |
|---|---|---|
| mod_TRM | تخفيض الرسوم بنسبة {p}% على مراحل سنوية خلال {n} سنوات إجمالاً، دون أي تخفيض في أول {m} سنوات | Duty reduced by {p}% in yearly stages over {n} years in total, with no reduction in the first {m} years |
| mod_TEPM | تخفيض الرسوم تدريجياً إلى 0% خلال {n} سنوات إجمالاً، دون أي تخفيض في أول {m} سنوات | Duty reduced gradually to 0% over {n} years in total, with no reduction in the first {m} years |
| mod_TRTO1 | تخفيض الرسوم إلى {p}% كحد أقصى | Duty reduced to {p}% at most |

## hi
| Key | Translation | Back-translation |
|---|---|---|
| mod_TRM | ड्यूटी कुल {n} सालों में सालाना चरणों में {p}% कम; पहले {m} साल कोई कटौती नहीं | Duty {p}% less in yearly steps over {n} years in total; no cut in the first {m} years |
| mod_TEPM | ड्यूटी कुल {n} सालों में चरणबद्ध रूप से 0%; पहले {m} साल कोई कटौती नहीं | Duty phased to 0% over {n} years in total; no cut in the first {m} years |
| mod_TRTO1 | ड्यूटी घटकर अधिकतम {p}% | Duty reduced to at most {p}% |

## te
| Key | Translation | Back-translation |
|---|---|---|
| mod_TRM | మొత్తం {n} సంవత్సరాల్లో ఏటా దశలవారీగా డ్యూటీ {p}% తగ్గింపు; మొదటి {m} సంవత్సరాలు తగ్గింపు లేదు | Over {n} years in total, duty cut by {p}% in yearly phases; no cut for the first {m} years |
| mod_TEPM | మొత్తం {n} సంవత్సరాల్లో డ్యూటీ దశలవారీగా 0% కి; మొదటి {m} సంవత్సరాలు తగ్గింపు లేదు | Over {n} years in total, duty in phases to 0%; no cut for the first {m} years |
| mod_TRTO1 | డ్యూటీ గరిష్ఠంగా {p}% కి తగ్గింపు | Duty cut to a maximum of {p}% |

## ta
| Key | Translation | Back-translation |
|---|---|---|
| mod_TRM | மொத்தம் {n} ஆண்டுகளில் ஆண்டுதோறும் படிப்படியாக டியூட்டி {p}% குறைப்பு; முதல் {m} ஆண்டுகளில் குறைப்பு இல்லை | Over {n} years in total, duty cut by {p}% step by step each year; no cut in the first {m} years |
| mod_TEPM | மொத்தம் {n} ஆண்டுகளில் டியூட்டி படிப்படியாக 0%-ஆகக் குறையும்; முதல் {m} ஆண்டுகளில் குறைப்பு இல்லை | Over {n} years in total, duty will fall gradually to 0%; no cut in the first {m} years |
| mod_TRTO1 | டியூட்டி அதிகபட்சம் {p}%-ஆகக் குறைப்பு | Duty cut to {p}% at most |

## ml
| Key | Translation | Back-translation |
|---|---|---|
| mod_TRM | ആകെ {n} വർഷം കൊണ്ട് വർഷംതോറും ഘട്ടംഘട്ടമായി ഡ്യൂട്ടി {p}% കുറയ്ക്കും; ആദ്യ {m} വർഷം കുറയ്ക്കില്ല | Over {n} years in total, duty will be cut by {p}% step by step each year; not cut in the first {m} years |
| mod_TEPM | ആകെ {n} വർഷം കൊണ്ട് ഡ്യൂട്ടി ഘട്ടംഘട്ടമായി 0% ആക്കും; ആദ്യ {m} വർഷം കുറയ്ക്കില്ല | Over {n} years in total, duty will be brought to 0% in stages; not cut in the first {m} years |
| mod_TRTO1 | ഡ്യൂട്ടി പരമാവധി {p}% ആയി കുറയ്ക്കും | Duty will be cut to a maximum of {p}% |

## kn
| Key | Translation | Back-translation |
|---|---|---|
| mod_TRM | ಒಟ್ಟು {n} ವರ್ಷಗಳಲ್ಲಿ ವಾರ್ಷಿಕ ಹಂತಗಳಲ್ಲಿ ಸುಂಕ {p}% ಕಡಿತ; ಮೊದಲ {m} ವರ್ಷಗಳಲ್ಲಿ ಕಡಿತ ಇಲ್ಲ | Over {n} years in total, duty cut by {p}% in yearly stages; no cut in the first {m} years |
| mod_TEPM | ಒಟ್ಟು {n} ವರ್ಷಗಳಲ್ಲಿ ಸುಂಕ ಹಂತಹಂತವಾಗಿ 0% ಗೆ; ಮೊದಲ {m} ವರ್ಷಗಳಲ್ಲಿ ಕಡಿತ ಇಲ್ಲ | Over {n} years in total, duty in stages to 0%; no cut in the first {m} years |
| mod_TRTO1 | ಸುಂಕ ಗರಿಷ್ಠ {p}% ಗೆ ಕಡಿತ | Duty cut to a maximum of {p}% |

## Doubts
- Not checked by a native speaker. In every language, "at most" in mod_TRTO1 might be read as a cap on the new
  rate (which is what we want) or, less likely, as "the cut is at most {p}%". The "cut to" ending (إلى / घटकर / కి / -ஆக / ആയി / ಗೆ)
  should make it the first reading.
- The Arabic "{n} سنوات" / "{m} سنوات" uses the plural that is correct only for 3 to 10. This is the same as the existing
  mod_TEP/mod_TR entries; if {m} can be 1, 2 or more than 10, the whole mod_* family would need number-aware strings.
- mod_TRTO ("cut to {p}% over {n} years") was not in this delta, so it still has no "at most", even though the same
  issue (lines already below {p}%) may apply to it.
