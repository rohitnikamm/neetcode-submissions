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
    vector<int> rightSideView(TreeNode* root) {
        //BFS for rightmost node
        vector<int> res; 
        //Queue
        queue<TreeNode*> q;
        q.push(root);

        // Loop till queue is empty
        while (!q.empty()) {
            TreeNode* right = nullptr; // initialize rightmost value to null
            int qLen = q.size(); // size of current level

            // Process nodes on this level
            for (int i = 0; i < qLen; i++) {
                // pop front node
                TreeNode* currNode = q.front();
                q.pop();

                if (currNode) {
                    right = currNode;
                    // Add children to queue
                    q.push(currNode->left);
                    q.push(currNode->right);

                }
            }
            // Add rightmost value from level to result
            if (right) {
                res.push_back(right->val); //pushback used to append to end of vector
            }
        }

        // Return res
        return res;
    }
};
