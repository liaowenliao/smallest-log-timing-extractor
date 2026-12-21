import os, re
os.chdir("/input")
name = os.listdir()[0]
open("/output/" + name[:-3] + ".out", "w").write(str(sum(int(x) for x in re.findall(r"took=(\d+)ms", open(name).read()))))
