class MinStack {
// extra stack to keep min val at top, one stack for normal order
private:
    std::stack<int> prefix;
    std::stack<int> main;
public:
    MinStack() {}
    
    void push(int val) {
        // push min val to prefix if its non empty already
        if (!prefix.empty()){
            int minVal = std::min(val, prefix.top());
            prefix.push(minVal);
        } else {
            prefix.push(val);
        }
        main.push(val);
    }
    
    void pop() {
        prefix.pop();
        main.pop();
    }
    
    int top() {
        return main.top();
    }
    
    int getMin() {
        return prefix.top();
    }
};
