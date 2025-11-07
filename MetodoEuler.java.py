import java.util.Scanner;


 #Programa que calcula la disminución de la concentración de un contaminante en un cuerpo de agua utilizando el método numérico de Euler.
 #Ecuación diferencial del modelo:
 #     dC/dt = -kC
 #Solución aproximada por Euler:
 #      C(n+1) = C(n) - k * C(n) * dt
 #
 #solis García Luis Manuel 

public class MetodoEuler {

    public static void main(String[] args) {

        Scanner input = new Scanner(System.in);

        #Se solicitan los valores iniciales del problema
        System.out.print("Ingrese la concentración inicial (C0) en mg/L: ");
        double C0 = input.nextDouble();

        System.out.print("Ingrese la constante de degradación (k) en 1/día: ");
        double k = input.nextDouble();

        System.out.print("Ingrese el número de días a simular: ");
        int dias = input.nextInt();

        System.out.print("Ingrese el tamaño de paso (dt) en días: ");
        double dt = input.nextDouble();

        #La concentración inicial es el primer valor en nuestra simulación
        double C = C0;

        #Encabezado de la tabla
        System.out.println("\nDía\tConcentración (mg/L)");
        System.out.println("---------------------------------");
        System.out.printf("%d\t%.6f\n", 0, C);

        #Ciclo que aplica el método de Euler
        for (int i = 1; i <= dias; i++) {
            C = C - (k * C * dt); // Fórmula de Euler
            System.out.printf("%d\t%.6f\n", i, C);
        }

        input.close();
    }
}
