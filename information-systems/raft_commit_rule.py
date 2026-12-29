"""The Raft leader rule for which log entry is safe to commit."""
def commit_index(match,log_terms,term,current):
    for n in range(len(log_terms),current,-1):
        if log_terms[n-1]==term and sum(i>=n for i in match)>len(match)/2: return n
    return current
