#include <stdio.h>
#include <math.h>

int main (){

    double radius = 0.0;
    double area = 0.0;
    const double PI = 3.14159;
    double surfaceArea = 0.0;
    double volume = 0.0;
    
    printf("Enter the radius of the sphere: ");
    scanf("%lf", &radius);

    area = PI * pow(radius, 2);
    surfaceArea = 4 * PI * pow(radius, 2);
    volume = (4.0 / 3.0) * PI * pow(radius, 3);


    printf("Area is: %.2lf\n", area);
    printf("Surface area is: %.2lf\n", surfaceArea);
    printf("Volume is: %.2lf\n", volume);


    return 0;
}




    //x = sqrt(x);
    //x = pow(x, 2); // exponent
    //x = round(x);
    //x = ceil(x); // round up
    //x = floor(x); // round down
    //x = abs(x); // distance from zero