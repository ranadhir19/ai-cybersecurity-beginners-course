# Run after the section 3c listing, in the same session: its scores() is reused.
# Margin = spam total minus wanted total. Positive leans spam, negative leans wanted;
# the size of the number is how sure the judge was.
for text, label in test:
    sc = scores(text)
    margin = sc["spam"] - sc["wanted"]
    print(f"margin {margin:+.2f} | predicted {predict(text)} | true {label}")
