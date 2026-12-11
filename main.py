"""Entry for make.fun bounty: One Line for 2027: Bitcoin and AI."""
import os
TEXT='By the end of 2027 Bitcoin will be above $150k, but the quieter story wins: AI agents will settle more small on-chain payments than humans do by hand.'
def main():
    assert 1<=len(TEXT)<=200
    out=os.environ.get("OUTPUT_DIR","/output")
    os.makedirs(out,exist_ok=True)
    open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(TEXT)
if __name__=="__main__": main()
