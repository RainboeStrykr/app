from automata.fa.nfa import NFA

nfa2 = NFA(
    states={'q0', 'q1', 'q2', 'q3'},
    input_symbols={'0', '1'},
    transitions={
        'q0': {'0': {'q0', 'q1'}, '1': {'q0'}},
        'q1': {'1': {'q2'}},
        'q2': {'0': {'q3'}}
    },
    initial_state='q0',
    final_states={'q3'}
)

tests = ['11010', '1010', '1001']
for string in tests:
    print(f"Input: {string}, Accepted? {nfa2.accepts_input(string)}")
