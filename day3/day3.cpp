#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <sstream>
#include <algorithm>

using namespace std;

vector<string> split(const string &s, char delimiter) {
    vector<string> parts;
    string token;
    stringstream ss(s);

    while (getline(ss, token, delimiter)) {
        parts.push_back(token);
    }
    return parts;
}

vector<vector<string>> readInput(const string &filename) {
    ifstream file(filename);
    vector<vector<string>> allTests;
    vector<string> current;
    string line;

    if (!file.is_open()) {
        cerr << "Error opening file." << endl;
        return allTests;
    }

    while (getline(file, line)) {
        if (line.empty()) {
            if (!current.empty()) {
                allTests.push_back(current);
                current.clear();
            }
        }
        else {
            vector<string> items = split(line, '\n');
            current.insert(current.end(), items.begin(), items.end());
        }
    }

    if (!current.empty()) {
        allTests.push_back(current);
    }

    return allTests;
}

long long findMaxJoltage(const vector<string> &joltageBanks, int num_of_digits) {
    long long sum = 0;
    for (const auto &bank : joltageBanks) {
        string maxJ = "";
        int startIdx = 0;
        for (int i = num_of_digits - 1; i >= 0; i--) {
            int nextIdx = distance(bank.begin(), max_element(bank.begin() + startIdx, bank.end() - i));
            maxJ += bank[nextIdx];
            startIdx = nextIdx + 1;
        }
        sum += stoll(maxJ);
    }

    return sum;
}

void solvePart1(const vector<vector<string>> &tests) {
    cout << "Part 1" << endl;
    for (int i = 0; i < tests.size(); i++) {
        long long ans = findMaxJoltage(tests[i], 2);
        cout << "Test case " << (i + 1) << ": " << ans << endl;
    }
}

void solvePart2(const vector<vector<string>> &tests) {
    cout << "Part 2" << endl;
    for (int i = 0; i < tests.size(); i++) {
        long long ans = findMaxJoltage(tests[i], 12);
        cout << "Test case " << (i + 1) << ": " << ans << endl;
    }
}

int main() {
    string filename = "input.txt";
    vector<vector<string>> tests = readInput(filename);

    solvePart1(tests);
    cout << endl;
    solvePart2(tests);

    return 0;
}