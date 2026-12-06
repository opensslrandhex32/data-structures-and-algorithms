#include <functional>
#include <iostream>
#include <limits>
#include <queue>
#include <utility>
#include <vector>

using namespace std;

struct Road {
    int neighbor;
    int length;
};

long long dijkstra(const vector<vector<Road>>& graph, int start, int finish) {
    const long long unreachable = numeric_limits<long long>::max();
    vector<long long> dist(graph.size(), unreachable);
    dist[start] = 0;

    using Entry = pair<long long, int>;
    priority_queue<Entry, vector<Entry>, greater<Entry>> queue;
    queue.emplace(0, start);
    while (!queue.empty()) {
        const auto [cur_dist, vertex] = queue.top();
        queue.pop();
        if (cur_dist != dist[vertex]) {
            continue;
        }
        if (vertex == finish) {
            return cur_dist;
        }

        for (const Road& road : graph[vertex]) {
            const long long new_dist = cur_dist + road.length;
            if (new_dist < dist[road.neighbor]) {
                dist[road.neighbor] = new_dist;
                queue.emplace(new_dist, road.neighbor);
            }
        }
    }

    return -1;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, K;
    cin >> N >> K;
    vector<vector<Road>> graph(N + 1);
    for (int i = 0; i < K; ++i) {
        int first, second, length;
        cin >> first >> second >> length;
        graph[first].push_back({second, length});
        graph[second].push_back({first, length});
    }

    int start, finish;
    cin >> start >> finish;
    cout << dijkstra(graph, start, finish) << '\n';
}
