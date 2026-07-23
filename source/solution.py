from typing import List

class Solution:
    def isValid(self, s: str) -> bool:
        # 🥞 Stack acts like a bracket waiting room.
        # We store every opening bracket here and wait for its matching partner.
        bracket_stack: List[str] = []

        # 🚶 Walk through the string one bracket at a time and verify the bracket journey.
        for bracket in s:

            # 🟢 Opening brackets enter the stack because they need a future partner.
            # Example:
            # "(" → waiting for ")"
            # "[" → waiting for "]"
            # "{" → waiting for "}"
            if (
                bracket == '('  or 
                bracket == '{'  or 
                bracket == '['
            ):  bracket_stack.append(bracket)

            # 🔴 Closing brackets must find their matching opening bracket.
            else:

                # 🚨 A closing bracket without any opening bracket is an invalid visitor.
                # Example: ")" has no one to match with.
                if len(bracket_stack) == 0: return False

                # 👀 The most recent opening bracket should be the first one to close.
                # We peek at the top of the stack because brackets follow LIFO order:
                # Last In → First Out, 
                # 🗑️ Remove the matched candidate from the stack.
                last_bracket_in_stack: str = bracket_stack.pop()

                # ⚔️ Check whether the closing bracket found its true partner.
                # Examples:
                # ✅ ")" should match "("
                # ✅ "}" should match "{"
                # ✅ "]" should match "["
                #
                # ❌ "(]" → Wrong partner
                # ❌ "{)" → Wrong partner
                if (
                    (bracket == ')' and last_bracket_in_stack != '(') or
                    (bracket == '}' and last_bracket_in_stack != '{') or
                    (bracket == ']' and last_bracket_in_stack != '[')
                ):  return False

        # 🏁 After processing the entire string:
        # If the stack still contains brackets, they were opened but never closed.
        #
        # Example:
        # "(((" → Remaining opening brackets ❌
        if len(bracket_stack) > 0:  return False

        # 🎉 Every bracket found its perfect partner and the order was correct.
        return True