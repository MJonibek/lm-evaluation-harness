PROMPT = "Select the correct answer!\n\nQuestion: {}\n{}\n\nAnswer:"

# level_en = {
#     "Primary": "primary school",
#     "Middle": "middle school",
#     "High": "high school",
#     "Univ": "university",
#     "Prof": "professional",
# }

alpa = ["A.", "B.", "C.", "D."]


def doc_to_text(doc):
    """
    Refactoring `prepare_data_en` to fit with the lm harness framework.
    https://github.com/mbzuai-nlp/ArabicMMLU/blob/main/util_prompt.py
    """

    # level = "" if not doc["Level"] else " for " + level_en[doc["Level"]]
    # country = "" if not doc["Country"] else " in " + doc["Country"]
    # main_meta_data = f"{doc['Subject']} question{level}{country}"

    question = (
        doc["question"]
    )

    options = []
    for i, opt in enumerate(doc['choices']):
        options.append(f"{alpa[i]} {opt}")

    doc_text = PROMPT.format(question, "\n".join(options))

    return doc_text


def doc_to_choice(doc):
    return [alpa[i] for i in range(4)]

def doc_to_target(doc):
    return alpa[doc['answer']]