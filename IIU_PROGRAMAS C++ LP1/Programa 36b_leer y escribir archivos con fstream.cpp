#include <iostream>
#include <fstream>
#include <string>

using namespace std;

int main() {
	ofstream salida ("datos.txt", ios::app);
	if(!salida){
		cout << "Error";
		return 1;
	}
	salida << "Nueva linea" << endl;
	salida.close();
}