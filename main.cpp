]#include <iostream>
#include <queue>
#include <string>
#include <fstream>
using namespace std;

struct Patient {
    string name;
    int priority;
    int id;
    bool operator<(const Patient& other) const {
        return priority > other.priority;
    }
};

int main() {
    priority_queue<Patient> pq;
    int choice, id = 1;
    while (true) {
        cout << "\n--- Emergency Care Priority System ---\n";
        cout << "1. Add Patient\n2. View Next Patient\n3. Treat Next Patient\n4. Exit\nEnter choice: ";
        cin >> choice;
        if (choice == 1) {
            Patient p;
            cout << "Enter Patient Name: ";
            cin >> p.name;
            cout << "Enter Priority (1-Critical, 2-Serious, 3-Normal): ";
            cin >> p.priority;
            p.id = id++;
            pq.push(p);
            ofstream file("patients.txt", ios::app);
            file << p.name << "," << p.priority << "\n";
            file.close();
            cout << "Patient added successfully.\n";
        } else if (choice == 2) {
            if (pq.empty()) cout << "No patients waiting.\n";
            else cout << "Next Patient: " << pq.top().name << " (Priority " << pq.top().priority << ")\n";
        } else if (choice == 3) {
            if (pq.empty()) cout << "No patients to treat.\n";
            else {
                cout << "Treating: " << pq.top().name << " (Priority " << pq.top().priority << ")\n";
                pq.pop();
                ofstream file("patients.txt");
                priority_queue<Patient> temp = pq;
                while(!temp.empty()){
                    file << temp.top().name << "," << temp.top().priority << "\n";
                    temp.pop();
                }
                file.close();
            }
        } else if (choice == 4) break;
        else cout << "Invalid choice.\n";
    }
    return 0;
}
