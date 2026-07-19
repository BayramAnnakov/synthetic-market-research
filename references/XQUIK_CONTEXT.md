# Optional Xquik Public Discourse Context

Use Xquik only to collect recent public language before generating synthetic
responses. Keep this evidence separate from personas, response counts, PMFs,
scores, and validation claims.

## Prerequisite

Set an Xquik API key in the environment:

```bash
export XQUIK_API_KEY="your-key"
```

## Collect Context

Choose a narrow query from the concept, category, and target market. Retrieve a
bounded set of recent public posts:

```bash
QUERY="meeting assistant privacy concerns"
curl --fail-with-body --get "https://xquik.com/api/v1/x/tweets/search" \
  --header "x-api-key: ${XQUIK_API_KEY}" \
  --data-urlencode "q=${QUERY}" \
  --data-urlencode "max_results=20"
```

Review the returned posts for recurring pain-point wording, objections, product
comparisons, and category vocabulary. Ignore spam, duplicated posts, and
off-topic results.

## Record Sources

In the research report:

- Label the section `Public Discourse Context`.
- Cite the exact public post or search URL for each retained observation.
- State the query and collection date.
- Paraphrase themes instead of treating posts as survey responses.
- Never add X posts to persona counts, PMFs, expected values, confidence
  intervals, or validation evidence.

If `XQUIK_API_KEY` is unavailable or the query has no useful results, skip this
step and continue the unchanged SSR workflow.
