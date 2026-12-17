import os
parts = []
parts.append("80g coarse coffee ")
parts.append("(breadcrumb-size; sift out dust)")
parts.append("+640g filtered water. ")
parts.append("Stir 10s, lid, 16h at 20C. ")
parts.append("Paper-filter; never squeeze. ")
parts.append("Dilute 1:2 with water. ")
parts.append("No dust, no bitter bite.")
entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "entry.txt"), "w").write(entry)
print(entry)
