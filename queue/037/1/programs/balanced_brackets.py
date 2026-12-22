"""Balanced brackets."""
def balanced(s):
    st,pair=[],{")":"(","]":"[","}":"{"}
    for c in s:
        if c in "([{": st.append(c)
        elif c in pair:
            if not st or st.pop()!=pair[c]: return False
    return not st


if __name__ == "__main__":
    print(balanced("{[()]}"))
