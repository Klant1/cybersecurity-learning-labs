# HTB Bash Scripting — Task 1: 40-Iteration Base64 Loop & Character Counter

> **Summary:** Study notes and troubleshooting log from solving the Hack The Box (HTB) Bash Scripting `for`-loop and character-counting exercise.

---

## Task Objective
Take the initial variable `var="nef892na9s1p9asn2aJs71nIsm"`, Base64-encode it **40 times** inside a `for` loop, store the resulting character length in `numberOfCharacters`, and use a second C-style `for` loop to count up to `numberOfCharacters` while printing both `${#var}` and `$counter`.

---

## Final Working Script
```bash
#!/bin/bash

# Variable to encode
var="nef892na9s1p9asn2aJs71nIsm"
counter=0

for counter in {1..40}
do
    var=$(echo $var | base64)
done

numberOfCharacters=$(echo -n "$var" | wc -c)

for ((i=0; i<=numberOfCharacters; i++))
do
    counter=$i
done

echo "${#var}"
echo "$counter"
```

---

## Problems I Ran Into & How I Fixed Them
* **Spaces around `=` & wrong brackets (`numberOfCharacters =${varlwc}`):**
  * *Problem:* Putting a space before `=` caused Bash to treat `numberOfCharacters` as a command (`command not found`). I also used `${...}` instead of `$(...)` for command substitution and typed the letter `l` instead of the pipe symbol `|`.
  * *Fix:* Changed to `numberOfCharacters=$(echo -n "$var" | wc -c)`.
* **Executing a variable as a command (`$(var|wc -c)`):**
  * *Problem:* Inside `$(...)`, Bash tried to execute a Linux program named `var` instead of reading the variable `$var`, producing `var: command not found` and leaving `numberOfCharacters` empty/`0`.
  * *Fix:* Passed `"$var"` into `echo -n` and piped it into `wc -c`.
* **Off-by-one loop (`i < numberOfCharacters`):**
  * *Problem:* Using `<` stopped `counter` at `numberOfCharacters - 1` (1 less than `${#var}`).
  * *Fix:* Changed the condition to `<=` (`i<=numberOfCharacters`).
* **Unicode `≤` instead of ASCII `<=`:**
  * *Problem:* The second loop used the Unicode symbol `≤` (`for ((i=0; i≤numberOfCharacters; i++))`), which caused a Bash syntax error.
  * *Fix:* Replaced `≤` with the two ASCII characters `<=`.

---

## Questions I Asked & Key Takeaways
* **`numberOfCharacters =${varlwc}` — what's wrong?** → No spaces around `=`, use `$(...)` to capture command output, use `|` (pipe) instead of `l`, and use `echo -n "$var" | wc -c`.
* **Why `numberOfCharacters=$(echo -n "$var" | wc -c)`?**
  * `echo -n "$var"` outputs the exact string **without** adding a trailing newline (`\n`).
  * `|` pipes that output directly into `wc -c`.
  * `wc -c` counts the bytes/characters.
  * `$(...)` captures that number so `numberOfCharacters=` can store it.
* **Why `echo "${#var}"` with double quotes `""`?** → Not strictly required for a plain number, but double-quoting every variable expansion is a safe, defensive Bash habit.
* **Can I write `counter = counter+1`?** → No. Without arithmetic syntax, Bash treats `counter+1` as literal text and spaces around `=` break assignment. Use `((counter++))`, `counter=$((counter + 1))`, or `let counter++`.
* **Why double parentheses `(( ... ))`?** → Single `( ... )` runs a subshell; double `(( ... ))` puts Bash into arithmetic mode.
* **How to echo the first 10 characters of an output?** → Pipe into `head -c 10` (initially tried `head 35`, which missed the `-c` flag and used `35` instead of `10`).
