# Saffron Abacus Credit: MLOps Lab

Saffron Abacus Credit is a fictional Pune lender of small personal loans. Over this semester you will build its loan risk system as a real ML pipeline: tested, versioned, containerised, orchestrated, scanned and released automatically.

## P0: Set up your workspace

1. Click **Use this template**, then **Create a new repository**.
2. Name it `mlops-lab-<your roll number>`, keep it **Public**, and click **Create repository**.
3. In your new repository, click **Code**, open the **Codespaces** tab and click **Create codespace on main**.
4. When the editor opens, run these commands in the terminal:

```bash
lab init <your roll number>
lab doctor
git add lab.json
git commit -m "P0: set roll number"
git push
lab check p00
```

5. Set your Codespaces idle timeout to 30 minutes (GitHub Settings, Codespaces).
6. Stop your codespace at the end of every session.
