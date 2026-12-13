import os
d=os.environ.get("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(d,exist_ok=True);open(os.path.join(d,"entry.txt"),"w",encoding="utf-8").write("You asked an AI agent for hello world in front of your boss, so I hid behind a 400-line config—if it broke, we could blame line 237 together instead of you deleting me alone.")
