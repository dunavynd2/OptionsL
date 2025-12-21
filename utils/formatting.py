def print_table(headers, rows):
    col_widths = [max(len(str(x)) for x in col) for col in zip(headers, *rows)]
    header_row = " | ".join(str(h).ljust(w) for h, w in zip(headers, col_widths))
    print(header_row)
    print("-" * len(header_row))
    for row in rows:
        print(" | ".join(str(x).ljust(w) for x, w in zip(row, col_widths)))
