from analyzer import analyze_post

print("=== LinkedIn Post Reviewer ===")
print("DISCLAIMER: This tool is for personal and educational use only.\n")
print("Paste your LinkedIn post draft below.")
print("When done, type END on a new line and press Enter.\n")

# Collect multi-line input
lines = []
while True:
    line = input()
    if line.strip() == "END":
        break
    lines.append(line)

post_text = "\n".join(lines)

if not post_text.strip():
    print("No text provided. Please try again.")
else:
    print("\nReviewing your post... please wait.\n")

    result = analyze_post(post_text)

    print("=== Review Results ===\n")
    print(result)

    save = input("\nWould you like to save the results to a file? (yes/no): ")
    if save.lower() == "yes":
        filename = input("Enter a filename (e.g. my_post_review): ")
        with open(f"{filename}.txt", "w", encoding="utf-8") as f:
            f.write("=== Original Post ===\n\n")
            f.write(post_text)
            f.write("\n\n=== Review Results ===\n\n")
            f.write(result)
        print(f"Results saved as {filename}.txt in your project folder.")