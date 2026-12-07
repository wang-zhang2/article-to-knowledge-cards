### Card 1 · An index is a sorted second copy of part of the data, bought with write cost

- **Key point**: The index bargain is explicit — you pay write cost to buy read speed.
- **Source**: "you pay write cost to buy read speed"

### Card 2 · Every index covering a changed column must be updated on write

- **Key point**: A table with six indexes performs roughly seven writes per insert, one for the heap and six for the index structures.
- **Detail**: This effect is called write amplification.
- **Source**: "one for the heap, six for the index structures"

### Card 3 · B-tree inserts in the middle of a key range may split pages and force a rebalance

- **Key point**: Random insert keys cost more than monotonically increasing keys, because sequential keys append to the rightmost page.
- **Source**: "Random insert keys therefore cost more than monotonically increasing keys"

### Card 4 · UUIDv4 primary keys are usually a poor default for InnoDB

- **Key point**: Time-ordered identifiers perform better as primary keys.
- **Source**: "UUIDv4 primary keys are usually a poor default for InnoDB"

### Card 5 · Indexes consume buffer pool memory and can slow reads once the working set no longer fits

- **Key point**: Pages of many indexes compete for memory, so less hot data stays cached.
- **Source**: "adding indexes can hurt reads as well"

### Card 6 · Index costs are structural, not absolute

- **Key point**: A read-mostly table can carry many indexes with little practical penalty, and covering indexes can remove table lookups entirely, often justifying the write cost.
- **Source**: "costs are structural, not absolute"

### Card 7 · The useful metric is the ratio of index maintenance to actual query benefit

- **Key point**: The number of indexes is not the metric that matters.
- **Source**: "the ratio of index maintenance to actual query benefit is"

Coverage: source is 1,611 characters; 7 cards produced. Not carded: the opening restatement of index purpose, the repeated explanation of write amplification, and rhetorical framing sentences.
