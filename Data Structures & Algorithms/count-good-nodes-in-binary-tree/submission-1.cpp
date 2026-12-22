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
    int goodNodes(TreeNode* root) {
        return dfs(root, (*root).val); // pass in pointer, int
    }
        

private:
    // DFS tree: if currNode >= maxValue, update maxValue then increment goodNodes
    int dfs(TreeNode* node, int maxVal) {
        if (!node) {
            return 0;
        }

        // Is curr node good? If yes, then set int res = 1
        int res = ((*node).val) >= maxVal ? 1 : 0;

        // Update max value counter
        maxVal = max(maxVal, (*node).val);

        // Recursive DFS on left and right subtree
        res += dfs((*node).left, maxVal);
        res += dfs((*node).right, maxVal);

        return res;
    }
};
