
class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:

        index = len(postorder) - 1
        positions = {value: i for i, value in enumerate(inorder)}

        def build(left, right):
            nonlocal index

            if left > right:
                return None

            root_val = postorder[index]
            index -= 1

            root = TreeNode(root_val)

            mid = positions[root_val]

            root.right = build(mid + 1, right)
            root.left = build(left, mid - 1)

            return root

        return build(0, len(inorder) - 1)
