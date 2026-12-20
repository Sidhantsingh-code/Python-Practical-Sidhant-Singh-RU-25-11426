import pandas as pd
import matplotlib.pyplot as plt

def main():
    data={"Student":[f"Student {i:02d}" for i in range(1,21)],
    "Python":[82,76,91,68,88,73,95,61,79,84,70,89,92,66,78,86,74,81,97,69],
    "DSA":[78,72,94,65,85,77,90,59,82,80,74,87,89,64,75,88,71,83,96,67],
    "Math":[74,69,88,72,81,70,93,63,77,86,68,84,90,71,73,82,76,79,94,65],
    "CN":[85,78,90,70,87,75,92,66,80,83,72,88,91,69,77,84,73,86,95,71],
    "PythonLab":[88,81,94,76,90,79,96,68,84,87,75,91,93,72,80,89,77,85,98,74]}
    df=pd.DataFrame(data); subjects=["Python","DSA","Math","CN","PythonLab"]
    df["Total"]=df[subjects].sum(axis=1); df["Percentage"]=df.Total/len(subjects)
    df["Grade"]=pd.cut(df.Percentage,[-1,39,59,69,79,100],labels=["F","D","C","B","A"])
    df.to_csv("student_performance.csv",index=False)
    averages=df[subjects].mean()
    plt.figure(figsize=(9,5)); bars=plt.bar(subjects,averages,label="Average marks")
    plt.title("Average Marks by Subject"); plt.ylabel("Average marks"); plt.ylim(0,100)
    plt.grid(axis="y",alpha=.3); plt.legend()
    for bar,val in zip(bars,averages):
        plt.text(bar.get_x()+bar.get_width()/2,val+1,f"{val:.1f}",ha="center")
    plt.tight_layout(); plt.savefig("average_subject_marks.png",dpi=300); plt.close()
    counts=df.Grade.value_counts().sort_index()
    explode=[.08 if g==counts.idxmax() else 0 for g in counts.index]
    plt.figure(figsize=(7,5)); plt.pie(counts,labels=counts.index,autopct="%1.1f%%",startangle=90,explode=explode)
    plt.title("Student Grade Distribution"); plt.legend(title="Grades")
    plt.tight_layout(); plt.savefig("grade_distribution.png",dpi=300); plt.close()
    plt.figure(figsize=(8,5)); plt.hist(df.Percentage,bins=7,edgecolor="black",label="Students")
    plt.title("Distribution of Overall Percentages"); plt.xlabel("Percentage"); plt.ylabel("Students")
    plt.grid(axis="y",alpha=.3); plt.legend(); plt.tight_layout()
    plt.savefig("percentage_histogram.png",dpi=300); plt.close()
    print(df.to_string(index=False)); print("\nSubject averages:\n",averages.round(2))
    print("\nGrade counts:\n",counts)
    print("\nSaved three 300-DPI PNG charts and student_performance.csv")

if __name__ == "__main__": main()
