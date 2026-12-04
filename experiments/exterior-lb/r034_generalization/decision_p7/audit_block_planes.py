"""Independent matrix-rank evaluation of the block-plane implication."""
from audit_block_lines import archived, basis, tiny


def accepts(columns, blocks):
    total = len(basis(columns))
    for block in blocks:
        if len(basis(columns[j] for j in block)) == 3:
            continue
        if len(basis(c for j,c in enumerate(columns) if j not in block)) == total:
            return False
    return True


if __name__ == "__main__":
    tiny(accepts)
    archived(accepts)
