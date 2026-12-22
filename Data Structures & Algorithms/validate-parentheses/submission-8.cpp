class Solution {
public:
    bool isValid(string s) {
        // ex: ([{])
        // stack
        std::stack<char> myStack;
        // hashmap for stack values
        std::unordered_map<char, char> matchingBrackets = {
            {')', '('},
            {']', '['},
            {'}', '{'},
        };

        // for:
        for ( char c:s ) {
            // if closing bracket
            if (matchingBrackets.count(c)) {
                // pop matching values from stack if stack non-empty
                if (!myStack.empty() && myStack.top() == matchingBrackets[c]) {
                    myStack.pop();
                } else {
                    return false;
                }
            } else {
                // add opening bracket to stack
                myStack.push(c);
            }
        }

        // if stack empty return True
        return myStack.empty();
    }
};
