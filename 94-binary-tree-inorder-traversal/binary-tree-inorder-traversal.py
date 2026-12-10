
class Solution(object):
    def inorderTraversal(self, root):
        result = []

        def inorder(node):
            # Base case: if node is None, stop
            if node is None:
                return

            # 1. Traverse left subtree
            inorder(node.left)

            # 2. Visit current node
            result.append(node.val)

            # 3. Traverse right subtree
            inorder(node.right)

        inorder(root)

        return result
