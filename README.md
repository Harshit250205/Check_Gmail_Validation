# 📧 Email Validator (Python)

This is a simple Python program that checks whether an email is valid or not based on custom rules.

## 🚀 Features

* Checks minimum length of email
* First character must be a letter
* Only one `@` symbol allowed
* `.` must be at correct position (`-3` or `-4`)
* No spaces allowed
* No uppercase letters allowed
* Only valid characters (`a-z`, `0-9`, `_`, `.`, `@`)

---

## 🧠 Logic Used

The program uses:

* `if-else` conditions
* `for` loop
* string methods like:

  * `isalpha()`
  * `isdigit()`
  * `isspace()`
  * `isupper()`


---

## 🧪 Example

| Input                                         | Output        |
| --------------------------------------------- | ------------- |
| [harshit@gmail.com](mailto:harshit@gmail.com) | ✅ Valid Email |
| [Harshit@gmail.com](mailto:Harshit@gmail.com) | ❌ Wrong Email |
| harshit@ gmail.com                            | ❌ Wrong Email |
| harshit@gmail                                 | ❌ Wrong Email |

---

## 📌 How to Run

1. Save the file as `email_validator.py`
2. Open terminal / command prompt
3. Run:

```
python email_validator.py
```

---

## 📚 Note

This is a basic validation project for learning purposes.
Real-world email validation is usually done using **Regex**.

---

## 👨‍💻 Author

Harshit
