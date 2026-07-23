# [🧩 Valid Parentheses — Can Every Bracket Find Its Perfect Match? 🔐](https://leetcode.com/problems/valid-parentheses/?envType=study-plan-v2&envId=top-interview-150)
### 📖 A Tiny Story
Deep inside the **Kingdom of Magical Brackets**, every opening bracket begins a journey to find its **perfect matching partner**. 🤝
- 🟢 **`(`** is searching only for **`)`**
- 🔵 **`[`** can only reunite with **`]`**
- 🟠 **`{`** belongs only with **`}`**

But there's one important rule...

If a bracket enters another bracket's world, the **inner traveler must return** first before the outer one can leave. 🪆

Your job is to inspect the given string and decide whether **every bracket successfully completes its journey** without breaking any of the kingdom's rules. 🏰✨

### 🧩 Problem Statement
Imagine each opening bracket is looking for its **perfect closing partner**. 💞

Your mission is to determine whether every bracket in the string forms a ***valid and well-ordered pair***.

The string **`s`** contains only these six characters:
- **`(`** and **`)`**
- **`[`** and **`]`**
- **`{`** and **`}`**

A string is considered ***valid*** only if ***every opening bracket*** is matched with the ***correct closing bracket***, and ***all brackets are closed in the proper order***.

#### ✅ Rules for a Valid String
**🎯 Rule 1: Every Opening Bracket Needs Its Perfect Match** <br>
Each opening bracket must be closed by the same type of bracket.
| Opening | Must Close With |
| ------- | --------------- |
| `(`     | `)`             |
| `[`     | `]`             |
| `{`     | `}`             |

**✔️ Valid :** **`() [] {}`** <br> 
**❌ Invalid :** **`(] [) {]`** <br> 
Different bracket types cannot become partners.

**🎯 Rule 2: Close Brackets in the Correct Order** <br>
Think of brackets as **nested treasure chests**. 📦 <br>
The last chest opened must always be the first one to close. <br>
**✔️ Valid :** **`([])`** <br>
**Order:** **`Open ( Open [ Close ] Close )`** <br>
Everything is perfectly nested. <br>
**❌ Invalid :** **`([)]`** <br>
Here, the outer bracket tries to close before the inner one. <br>
The nesting order is broken.

**🎯 Rule 3: No Lonely Closing Brackets** <br>
Every closing bracket must have its matching opening bracket waiting for it. <br>
**✔️ Valid :** **`()`** <br>
**❌ Invalid :** **`)(`** <br>
The first bracket closes before anything was opened.

#### 📝 Examples
- **🌱 Example 1 — The Perfect Beginning** <br>
    **s = `"()"`**, <br>
    **output = `true`**

    **💡 What's Happening?** <br> **-** **`(`** opens. <br> **-** **`)`** closes it.

    The pair matches perfectly. <br>
    **✅ Result:** Valid.

- **🎉 Example 2 — Every Bracket Finds Its Partner** <br>
    **s = `"()[]{}"`** <br>
    **output = `true`**

    **💡 What's Happening?** <br> There are three separate bracket pairs: <br> **`() [] {}`** 

    Each pair is complete and correctly matched. <br>
    **✅ Result:** Valid.

- **💔 Example 3 — The Wrong Partner Appears** <br>
    **`s = "(]"`** <br>
    **Output = `false`**

    **💡 What's Happening?** <br> The opening parenthesis **`(`** is expecting **`)`**. <br> Instead, it encounters **`]`**.

    The pair doesn't match. <br>
    **❌ Result:** Invalid.

- **🪆 Example 4 — Perfectly Nested Adventure** <br>
    **`s = "([])"`** <br>
    **output = `true`**

    **What's Happening?** <br> The brackets are opened and closed in the correct order. <br> **`Open ( Open [ Close ] Close )`**

    The inner pair finishes before the outer pair. <br>
    **✅ Result:** Valid.

- **💥 Example 5 — The Journey Goes Wrong** <br>
    **s = `"([)]"`** <br>
    **output = `false`**

    **💡 What's Happening?** <br> Every bracket has a matching partner, but they reunite in the wrong order. <br>
    **`Open ( Open [ Close ) Close ]`**

    The square bracket should close before the parenthesis. <br>
    **❌ Result:** Invalid.

#### 📌 Constraints
- **`1 <= s.length <= 10⁴`**
- The string consists **only** of the following characters: <br> **`( , ) , [ , ] , { , }`**

#### 🎯 Key Takeaway
Think of every opening bracket as starting an adventure to find its matching companion. 🗺️

The journey is successful only if:
- 🤝 Every opening bracket finds the correct closing bracket.
- 🪆 Nested brackets return in the correct order.
- 🚫 No bracket is left unmatched.

Only then can the magical kingdom declare the string ***valid***. ✨🏰

---
### 🥞 Approach: Stack-Based Bracket Matching — The Bracket Guardian 🛡️✨
#### 🌟 Intuition
Imagine a magical bracket kingdom 🏰 where every opening bracket starts a promise:
- **`(`** promises to find **`)`**
- **`[`** promises to find **`]`**
- **`{`** promises to find **`}`**

But there is one golden rule of the kingdom:
> ***The last bracket that enters must be the first one to leave. 🔄***

For example: **`({[]})`** <br>
The journey begins: **`Open ( Open { Open [ Close ] Close } Close )`** <br>
The innermost bracket **`[`** must be completed before **`{`**, and **`{`** must be completed before **`(`**. <br>
This behavior perfectly matches a **Stack 📚** because a stack follows:
> ***LIFO (Last In → First Out)***

Like a stack of plates 🍽️:
- The last plate placed on top is the first plate removed.
- The last opened bracket should be the first bracket closed.

#### 🧠 Core Idea
We maintain a stack that stores all the **unmatched opening brackets**. <br>
While scanning the string:

**🟢 When we see an opening bracket:**

We place it into the stack because it is waiting for its matching partner.

**Example :** **`Input: "({"`** <br>
**Stack journey :** **`[ --> ( --> { --> ]`** <br>
The stack remembers the order of unfinished brackets.

**🔴 When we see a closing bracket:**

We check:
1. Is there any opening bracket available?
    - If not → invalid ❌
2. Does the latest opening bracket match this closing bracket?
    - If yes → remove it from the stack ✅
    - If no → invalid ❌

**Example :** **`Input: "([])"`** <br>
**Processing :** <br>
**- `( -> Stack: [ ( ]`** <br>
**- `[ -> Stack: [ (, [ ]`** <br>
**- `] Match found! Stack: [ ( ]`** <br>
**- `) Match found! Stack: [ ]`**

Everything is perfectly balanced 🎯

#### 🚀 Algorithm Steps
**Step 1️⃣ — Create an Empty Stack** <br>
Create a stack to store opening brackets. <br>
**`bracket_stack = []`**

**Step 2️⃣ — Traverse Each Character** <br>
Visit every bracket in the string one by one. <br>
**`for each bracket in string:`**

**Step 3️⃣ — Handle Opening Brackets** <br>
If the current bracket is: **`(`, `{`, `[`**, push it into the stack. <br>
**Example :** **`Input: "{["`** <br>
**Stack:** **`stack< { [ >`**

**Step 4️⃣ — Handle Closing Brackets** <br>
If the current bracket is: **`)`, `}`, `]`**, perform validation. <br>
- **Case 1: Stack is Empty 🚨** <br>
There is no opening bracket to match. <br>
**Example : `Input: ")"`**, Invalid because nothing opened before closing. <br>
**Return : `False`**

- **Case 2: Compare With Latest Opening Bracket 🔍** <br>
Look at the top of the stack. <br>
**Example : `Input: (]`** <br>
**Stack:** **`stack< ( >`** <br>
**Current closing bracket: `]`** <br>
**Expected: `)`**, Mismatch detected ❌ <br>
**Return: `False`**

- **Case 3: Matching Pair Found ✅** <br>
Remove the opening bracket from the stack. <br>
**Example : `Input: ()`** <br>
**Stack before : `stack< >`** <br>
**After matching: `[]`**

**Step 5️⃣ — Check Remaining Brackets** <br>
After processing the entire string:
- Empty stack → all brackets matched ✅
- Non-empty stack → some brackets never closed ❌

**Example: `Input: (((`** <br>
**Remaining stack: `stack< ( ( ( >`**, Invalid <br> 
**Return: `False`**

#### 📝 Pseudocode
```
FUNCTION isValid(string):

    CREATE empty stack

    FOR each bracket in string:

        IF bracket is an opening bracket:
            PUSH bracket into stack

        ELSE:

            IF stack is empty:
                RETURN false

            top_bracket = stack top element

            REMOVE top element from stack

            IF bracket does not match top_bracket:
                RETURN false


    IF stack is not empty:
        RETURN false

    RETURN true
```

#### ⏱️ Complexity Analysis
- **🕒 Time Complexity: `O(n)`** <br>
    Where **`n`** is the length of the string. <br>
    Why?
    - We visit each bracket exactly once.
    - Each bracket is pushed into or removed from the stack only once.

    **Example: `s = "({[]})"`** <br>
    **6 characters → 6 operations.** 
    
    Therefore: **`O(n)`**

- **💾 Space Complexity: `O(n)`** <br>
    In the worst case, all characters are opening brackets. <br>
    **Example: `s = "((((("`** <br>
    The stack stores every bracket: **`stack < ( ( ( ( ( >`** 

    Therefore: **`O(n)`**

#### 🏆 Why This Approach Is Powerful
- ✨ Natural Fit: The problem follows a Last-In-First-Out pattern, exactly like a stack.
- ⚡ Efficient: No unnecessary comparisons or repeated scanning.
- 🧩 Handles All Cases: 
    - Correct nesting ✅
    - Wrong bracket type ❌
    - Missing closing bracket ❌
    - Extra closing bracket ❌

#### 🎯 Final Takeaway
The stack acts as a ***guardian of bracket order*** 🛡️. <br>
Every opening bracket enters the kingdom and waits patiently.
Every closing bracket must prove it belongs with the latest waiting bracket. <br>
Only when every bracket finds its perfect partner does the kingdom declare: <br> 
✨ "***The bracket sequence is valid!***" 🏰✅

---