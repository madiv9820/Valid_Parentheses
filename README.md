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