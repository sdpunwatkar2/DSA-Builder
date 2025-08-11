// Binary Search - Java implementation
import java.util.*;
public class BinarySearch {
    public static int binarySearch(int[] a, int target){
        int lo=0, hi=a.length-1;
        while(lo<=hi){
            int mid = lo + (hi-lo)/2;
            if(a[mid]==target) return mid;
            else if(a[mid]<target) lo = mid+1;
            else hi = mid-1;
        }
        return -1;
    }
    public static void main(String[] args){
        Scanner sc=new Scanner(System.in);
        String line = sc.nextLine();
        String[] parts = line.trim().split("\\s+");
        int[] a = new int[parts.length];
        for(int i=0;i<parts.length;i++) a[i]=Integer.parseInt(parts[i]);
        int t = sc.nextInt();
        System.out.println(binarySearch(a,t));
    }
}
