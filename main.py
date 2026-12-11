"""
Day 01 - Python Basics: Personal Intro Card Generator
------------------------------------------------------
A tiny beginner-friendly tool that asks for your details
and prints a neat introduction card you can copy anywhere.

Concepts used: print(), variables, input(), f-strings.
No libraries needed - just Python 3.
"""


def ask(prompt, default):
    """Ask a question; if the user just presses Enter, use the default."""
    answer = input(prompt).strip()
    return answer if answer else default


def main():
    print("🐍 Personal Intro Card Generator")
    print("Answer a few questions (press Enter to use the example value).\n")

    # Variables store the answers so we can reuse them below.
    name = ask("Your name [Alex]: ", "Alex")
    role = ask("Your role / what you are learning [Python beginner]: ", "Python beginner")
    city = ask("Your city [Bengaluru]: ", "Bengaluru")
    hobby = ask("Your favourite hobby [coding]: ", "coding")
    goal = ask("Your goal this year [build useful projects]: ", "build useful projects")

    # Build the card with f-strings (text with variables inside { }).
    line = "=" * 44
      print("\n" + line)
      print(f"👋 Hi, I'm {name}!")
      print(f"💼 {role} based in {city}")
      print(f"🎨 I enjoy {hobby}")
      print(f"🎯 My goal: {goal}")
      print(line)
      print("\nNice to meet you! Copy the card above to share your intro. ✨")


if __name__ == "__main__":
    main()
