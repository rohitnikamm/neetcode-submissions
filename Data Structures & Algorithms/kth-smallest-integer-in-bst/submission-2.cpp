/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    int kthSmallest(TreeNode* root, int k) {
        // Create a stack and pointer to root
        stack<TreeNode*> stack;
        TreeNode* curr = root;

        // While stack has values OR not at empty node
        while (!stack.empty() || curr != nullptr) {
            // Add value to stack and go as far down left subtree until we reach null node
            while (curr != nullptr) {
                stack.push(curr);
                curr = (*curr).left;
            }

            // Go to previous node (at top of stack) and pop it (when popped it means it is visited)
            curr = stack.top();
            stack.pop();

            // Decrement k
            k--;

            // If k is 0 that means the curr pointer is the kth smallest int in tree
            if (k == 0) {
                return (*curr).val;
            }

            // Move pointer to right subtree
            curr = (*curr).right;
        }

        return -1; // should have solved by now :(  
    }
};
