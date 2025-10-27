from automata.fa.dfa import DFA

dfa = DFA(
    states={'q0', 'q1', 'q2', 'q3'},
    input_symbols={'0', '1'},
    transitions={
        'q0': {'0': 'q0', '1': 'q1'},
        'q1': {'0': 'q0', '1': 'q2'},
        'q2': {'0': 'q0', '1': 'q3'},
        'q3': {'0': 'q0', '1': 'q3'}
    },
    initial_state='q0',
    final_states={'q3'}
)

tests = ['11', '1011', '1100']
for string in tests:
    print(f"Input: {string}, Accepted? {dfa.accepts_input(string)}")
