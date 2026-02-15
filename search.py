import sys
import webbrowser

# Read command line input
query = " ".join(sys.argv[1:2])

if not query:
    print("Please provide a search query")
    sys.exit(1)

# Google search URL
url = f"https://www.google.com/search?q={query}"

# Open in browser
webbrowser.open(url)
