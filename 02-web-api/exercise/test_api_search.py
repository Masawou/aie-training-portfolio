from api_search import lookup

def test_lookup_returns_all_fields():
    info_list = {"full_name": "anthropics/claude-code","stargazers_count": 140309, "description": "Claude Code is an agentic coding tool that lives in your terminal, understands your codebase, and helps you code faster by executing routine tasks, explaining complex code, and handling git workflows - all through natural language commands."}
    assert lookup(info_list) == ("anthropics/claude-code", 140309, "Claude Code is an agentic coding tool that lives in your terminal, understands your codebase, and helps you code faster by executing routine tasks, explaining complex code, and handling git workflows - all through natural language commands.")

def test_lookup_returns_two_fields():
    info_list = {"full_name": "anthropics/claude-code", "description": "Claude Code is an agentic coding tool that lives in your terminal, understands your codebase, and helps you code faster by executing routine tasks, explaining complex code, and handling git workflows - all through natural language commands."}
    assert lookup(info_list) == ("anthropics/claude-code", "Unknown", "Claude Code is an agentic coding tool that lives in your terminal, understands your codebase, and helps you code faster by executing routine tasks, explaining complex code, and handling git workflows - all through natural language commands.")
