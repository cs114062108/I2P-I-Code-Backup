def extract_columns(csv: str, indices: str):
    # Your code here:
    inds = list(map(int, indices.split()))
    csv_list = csv.split("\n")
    for i in range(len(csv_list)):
        csv_list[i] = csv_list[i].split(",")
    csv_o = []
    for ln in csv_list:
        csv_o.append(",".join([ln[ind] for ind in inds]))
    csv_o = "\n".join(csv_o)
    return csv_o

# Read the CSV input until EOF
csv_lines = []
while True:
    try:
        line = input()
        if line.strip() == "":
            continue
        csv_lines.append(line)
    except EOFError:
        break

# First line = indices
ind_line = csv_lines[0]

# Remaining lines = CSV data
csv_str = "\n".join(csv_lines[1:])

# Process
print(extract_columns(csv_str, ind_line))
