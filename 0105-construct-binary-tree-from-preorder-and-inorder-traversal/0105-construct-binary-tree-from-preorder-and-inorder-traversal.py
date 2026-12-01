
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        index = 0
        positions = {value: i for i, value in enumerate(inorder)}

        def build(left, right):
            nonlocal index

            if left > right:
                return None

            root_val = preorder[index]
            index += 1

            root = TreeNode(root_val)

            mid = positions[root_val]

            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(inorder) - 1)
