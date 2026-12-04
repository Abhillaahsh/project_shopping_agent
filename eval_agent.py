"""Simple checks for shopping-agent tool use and answer quality."""

import json


TEST_CASES = [
	{
		"query": "organic honey under $20",
		"expected": {"name": "search_products", "arguments": {"is_organic": True, "max_price": 20}},
	},
	{
		"query": "running shoes under $80",
		"expected": {"name": "search_products", "arguments": {"category": "running shoes", "max_price": 80}},
	},
]


def _read_call(call):
	"""Return a tool call's name and arguments (including JSON-string arguments)."""
	function = call.get("function", call)
	name = function.get("name") or call.get("name")
	arguments = function.get("arguments", call.get("arguments", {}))
	if isinstance(arguments, str):
		arguments = json.loads(arguments)
	return name, arguments


def check_tool_calls(actual_calls, expected_calls):
	"""Assert the agent made the expected tool calls and passed expected values."""
	assert len(actual_calls) == len(expected_calls), (
		f"Expected {len(expected_calls)} tool call(s), got {len(actual_calls)}"
	)
	for actual, expected in zip(actual_calls, expected_calls):
		name, arguments = _read_call(actual)
		assert name == expected["name"], f"Expected {expected['name']}, got {name}"
		for key, value in expected["arguments"].items():
			assert arguments.get(key) == value, f"Expected {key}={value!r}, got {arguments.get(key)!r}"


def score_response(query, response, products, judge):
	"""Use an LLM judge callable to score relevance, correctness, and numbered format.

	``judge`` receives a prompt and returns a JSON string or dict with 1-5 scores.
	"""
	prompt = f"""Score the answer from 1 to 5 for relevance, correctness (whether it
shows products matching the request), and format_compliance (whether products are
shown as a numbered list). Use the product results as the source of truth.
Return only JSON with keys relevance, correctness, format_compliance, and reason.

User request: {query}
Product results: {json.dumps(products, default=str)}
Agent answer: {response}
"""
	result = judge(prompt)
	return json.loads(result) if isinstance(result, str) else result


def evaluate(agent, judge):
	"""Run both evaluations. Agent returns tool_calls, response, and products."""
	results = []
	for case in TEST_CASES:
		output = agent(case["query"])
		check_tool_calls(output.get("tool_calls", []), [case["expected"]])
		scores = score_response(
			case["query"],
			output.get("response", ""),
			output.get("products", []),
			judge,
		)
		results.append({"query": case["query"], "tool_calls_passed": True, "scores": scores})
	return results
