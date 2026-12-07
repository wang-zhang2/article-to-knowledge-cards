# Why Every Index Costs You Writes

A database index is a second copy of part of your data, sorted for fast lookup. That is the whole bargain: you pay write cost to buy read speed.

When a row is inserted, updated, or deleted, every index that covers the changed columns must be updated too. A table with six indexes performs roughly seven writes per insert: one for the heap, six for the index structures. This is called write amplification, and it is the main reason write-heavy tables should carry as few indexes as the read patterns actually require.

B-tree indexes keep their entries ordered, so an insert in the middle of the key range may split a page and force a rebalance. Random insert keys therefore cost more than monotonically increasing keys: sequential inserts append to the rightmost page, while random keys scatter across the tree. This is why UUIDv4 primary keys are usually a poor default for InnoDB, and why time-ordered identifiers perform better.

Indexes also consume memory. Pages compete for the buffer pool, so a table with many indexes may keep less of its hot data in memory, which in turn slows reads. In other words, adding indexes can hurt reads as well, once the working set no longer fits.

One caveat worth stating plainly: these costs are structural, not absolute. A read-mostly table with a handful of queries can carry many indexes with no practical penalty, and covering indexes can remove table lookups entirely, which often makes them worth the write cost. The number of indexes is not the metric that matters; the ratio of index maintenance to actual query benefit is.
