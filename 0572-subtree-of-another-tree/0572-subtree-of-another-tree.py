class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        def serialize(node: TreeNode | None, out: list[str]) -> None:
            if not node:
                out.append("#")
                return
            out.append(f"^{node.val}")
            serialize(node.left, out)
            serialize(node.right, out)

        root_seq, sub_seq = [], []
        serialize(root, root_seq)
        serialize(subRoot, sub_seq)

        return "".join(sub_seq) in "".join(root_seq)