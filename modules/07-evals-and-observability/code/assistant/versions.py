# Two versions of the assistant. v1 is Module 5's Project 1. v2 is a proposed change (one pull request):
# a friendlier prompt, and a lower relevance gate so questions with typos stop being refused.
RULES_V1 = ("Answer in one or two sentences using only the numbered sources, and give the number "
            "of the source you used. If the sources do not contain the answer, the answer is: I don't know.")
RULES_V2 = ("You are Northwind's friendly help assistant. Answer warmly in one or two sentences "
            "using the numbered sources, and give the number of the source you used. Always be helpful.")
VERSIONS = {
    "v1": dict(rules=RULES_V1, min_score=0.0),     # min_score: refuse when the best reranker score is below this
    "v2": dict(rules=RULES_V2, min_score=-4.0),
}
ACTIVE = "v1"          # the version the app runs and CI evaluates; a pull request that changes it gets gated
