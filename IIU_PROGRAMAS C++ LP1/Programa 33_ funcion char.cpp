#include <iostream>
#include <string>
#include <algorithm>
#include <cctype>

using namespace std;

int main() {
	char saludo[5]={'H','O','L','A','\0'};
	char saludo2[]="HOLA";
	cout << saludo << endl;
	cout << saludo2 << endl;
	cout << "Tamanio de memoria: " << sizeof(saludo2) << endl;
	for (int i = 0; saludo2[i]!='\0'; i++)
	cout << "Casilla " << i << " : " << saludo2[i]<< endl; 
	return 0;
}