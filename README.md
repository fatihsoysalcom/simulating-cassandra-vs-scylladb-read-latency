# Simulating Cassandra vs ScyllaDB Read Latency

A Python simulation demonstrating why Discord migrated from Apache Cassandra to ScyllaDB, focusing on how C++ thread-per-core architecture eliminates Java JVM garbage collection spikes to achieve predictable P99 tail latencies.

## Language

`python`

## How to Run

python3 simulation.py

## Original Article

This example accompanies the Turkish article: [Discord'un Cassandra'dan ScyllaDB'ye Geçiş Hikayesi](https://fatihsoysal.com/blog/discordun-cassandradan-scylladbye-gecis-hikayesi/).

## License

MIT — see [LICENSE](LICENSE).
