#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <sstream>

using namespace std;

vector<string> split(const string &s, char delimiter)
{
    vector<string> parts;
    string token;
    stringstream ss(s);

    while (getline(ss, token, delimiter))
    {
        parts.push_back(token);
    }
    return parts;
}

vector<vector<string>> readInput(const string &filename)
{
    ifstream file(filename);
    vector<vector<string>> allTests;
    vector<string> current;
    string line;

    if (!file.is_open())
    {
        cerr << "Error opening file." << endl;
        return allTests;
    }

    while (getline(file, line))
    {
        if (line.empty())
        {
            if (!current.empty())
            {
                allTests.push_back(current);
                current.clear();
            }
        }
        else
        {
            vector<string> items = split(line, ',');
            current.insert(current.end(), items.begin(), items.end());
        }
    }

    if (!current.empty())
    {
        allTests.push_back(current);
    }

    return allTests;
}

bool isValid(const string &id, int maxParts)
{
    int length = id.length();

    for (int parts = 2; parts <= maxParts; parts++)
    {
        if (length % parts == 0)
        {
            int partLength = length / parts;
            string part = id.substr(0, partLength);
            bool isRepeating = true;

            for (int i = 1; i < parts; i++)
            {
                if (part != id.substr(i * partLength, partLength))
                {
                    isRepeating = false;
                    break;
                }
            }
            if (isRepeating)
            {
                return false;
            }
        }
    }

    return true;
}

long long sumInvalidIDs(const vector<string> &ranges, bool isOnlyHalved)
{
    long long sum = 0;
    for (const auto &range : ranges)
    {
        vector<string> parts = split(range, '-');
        long long start = stoll(parts[0]);
        long long end = stoll(parts[1]);

        for (long long id = start; id <= end; id++)
        {
            int maxParts = 2;
            if (!isOnlyHalved)
            {
                maxParts = to_string(id).length();
            }
            if (!isValid(to_string(id), maxParts))
            {
                sum += id;
            }
        }
    }
    return sum;
}

void solvePart1(const vector<vector<string>> &tests)
{
    cout << "Part 1" << endl;
    for (int i = 0; i < tests.size(); i++)
    {
        long long ans = sumInvalidIDs(tests[i], true);
        cout << "Test case " << (i + 1) << ": " << ans << endl;
    }
}

void solvePart2(const vector<vector<string>> &tests)
{
    cout << "Part 2" << endl;
    for (int i = 0; i < tests.size(); i++)
    {
        long long ans = sumInvalidIDs(tests[i], false);
        cout << "Test case " << (i + 1) << ": " << ans << endl;
    }
}

int main()
{
    string filename = "input.txt";
    vector<vector<string>> tests = readInput(filename);

    solvePart1(tests);
    cout << endl;
    solvePart2(tests);

    return 0;
}
