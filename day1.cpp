#include <iostream>
#include <fstream>
#include <string>
#include <vector>

using namespace std;

vector<vector<string>> readInput(const string &filename)
{
    ifstream file(filename);
    vector<vector<string>> allTests;
    vector<string> current;
    string line;

    if (!file.is_open())
    {
        cerr << "Error opening file.\n";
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
            current.push_back(line);
        }
    }

    // Handle last test case if no trailing empty line
    if (!current.empty())
    {
        allTests.push_back(current);
    }

    return allTests;
}

int findPassword(const vector<string> &input, bool countPassZero)
{
    int password = 0;
    int curr = 50;

    for (const auto &rot : input)
    {
        char dir = rot[0];
        int value = stoi(rot.substr(1));

        if (value >= 100)
        {
            if (countPassZero)
            {
                password += value / 100;
            }
            value %= 100;
        }

        int next;
        if (dir == 'L')
        {
            next = curr - value;
            if (next < 0)
            {
                if (countPassZero && curr > 0)
                {
                    password++;
                }
                next += 100;
            }
        }
        else
        {
            next = curr + value;
            if (next >= 100)
            {
                if (countPassZero && next != 100) //if next is exactly 100, we land on 0 but do not pass it
                {
                    password++;
                }
                next %= 100;
            }
        }
        curr = next;        

        if (curr == 0)
        {
            password++;
        }
    }

    return password;
}

void solvePart1(const vector<vector<string>> &tests)
{
    cout << "Part 1\n";
    for (int i = 0; i < tests.size(); i++)
    {
        int ans = findPassword(tests[i], false);
        cout << "Test case " << (i + 1) << ": " << ans << endl;
    }
}

void solvePart2(const vector<vector<string>> &tests)
{
    cout << "Part 2\n";
    for (int i = 0; i < tests.size(); i++)
    {
        int ans = findPassword(tests[i], true);
        cout << "Test case " << (i + 1) << ": " << ans << endl;
    }
}

int main()
{
    vector<vector<string>> input = readInput("day1_input.txt");
    solvePart1(input);
    cout << endl;
    solvePart2(input);
    return 0;
}