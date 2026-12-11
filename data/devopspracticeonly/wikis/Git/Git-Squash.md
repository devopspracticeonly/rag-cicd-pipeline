<html>
<body>
<!--StartFragment--><html><head></head><body><p>Yes. The most important thing to understand is that <strong>squash is not a separate Git command</strong> in the usual workflow. You normally perform a squash using <strong>interactive rebase</strong>.</p><p>Think of it like this:</p><pre><code class="language-text">Before:

A---B---C---D---E---F
        main   \ 
                feature

D = Add login
E = Fix login
F = Fix typo

After squash:

A---B---C---G
             \
              G = Login feature</code></pre><p><code inline="">D + E + F</code> are combined into one new commit <code inline="">G</code>.</p><hr><h1>1. Why do we need Squash?</h1><p>Imagine you're developing a feature and during development you create many small commits:</p><pre><code class="language-text">Add login
Fix login
Fix login again
Fix typo
Fix validation
Fix validation again
Update comments
Final fix</code></pre><p>Your Git history becomes messy:</p><pre><code class="language-text">abc123 Final fix
def456 Update comments
ghi789 Fix validation again
jkl012 Fix validation
mno345 Fix typo
pqr678 Fix login again
stu901 Fix login
xyz123 Add login</code></pre><p>Before merging the feature into <code inline="">main</code>, you may want:</p><pre><code class="language-text">abc999 Add login feature</code></pre><p>This makes the history much cleaner.</p><hr><h1>2. Important Concept: <code inline="">pick</code> and <code inline="">squash</code></h1><p>When you run:</p><pre><code class="language-bash">git rebase -i HEAD~4</code></pre><p>Git opens:</p><pre><code class="language-text">pick commit1 Add login
pick commit2 Fix login
pick commit3 Fix validation
pick commit4 Fix typo</code></pre><h3><code inline="">pick</code></h3><p>Means:</p><blockquote><p>Keep this commit as it is.</p></blockquote><h3><code inline="">squash</code></h3><p>Means:</p><blockquote><p>Combine this commit with the previous commit.</p></blockquote><p>So:</p><pre><code class="language-text">pick commit1 Add login
squash commit2 Fix login
squash commit3 Fix validation
squash commit4 Fix typo</code></pre><p>becomes:</p><pre><code class="language-text">Add login</code></pre><p>One commit.</p><hr><h1>3. HANDS-ON LAB 1 — Basic Squash</h1><p>Let's do it from scratch.</p><h2>Step 1: Create repository</h2><pre><code class="language-bash">mkdir git-squash-lab
cd git-squash-lab

git init</code></pre><p>Configure user if required:</p><pre><code class="language-bash">git config user.name "DevOps User"
git config user.email "devops@example.com"</code></pre><hr><h2>Step 2: Create initial commit</h2><pre><code class="language-bash">echo "Application" &gt; app.txt

git add app.txt
git commit -m "Initial application"</code></pre><p>Check:</p><pre><code class="language-bash">git log --oneline</code></pre><p>Output:</p><pre><code class="language-text">abc1111 Initial application</code></pre><hr><h1>4. Create Multiple Bad/Small Commits</h1><p>Now imagine you're developing a login feature.</p><h3>Commit 1</h3><pre><code class="language-bash">echo "Login page" &gt;&gt; app.txt

git add .
git commit -m "Add login page"</code></pre><h3>Commit 2</h3><pre><code class="language-bash">echo "Username validation" &gt;&gt; app.txt

git add .
git commit -m "Add username validation"</code></pre><h3>Commit 3</h3><pre><code class="language-bash">echo "Password validation" &gt;&gt; app.txt

git add .
git commit -m "Add password validation"</code></pre><h3>Commit 4</h3><pre><code class="language-bash">echo "Login error handling" &gt;&gt; app.txt

git add .
git commit -m "Fix login error handling"</code></pre><h3>Commit 5</h3><pre><code class="language-bash">echo "Login logging" &gt;&gt; app.txt

git add .
git commit -m "Add login logging"</code></pre><p>Check:</p><pre><code class="language-bash">git log --oneline</code></pre><p>You should have:</p><pre><code class="language-text">5555555 Add login logging
4444444 Fix login error handling
3333333 Add password validation
2222222 Add username validation
1111111 Add login page
aaaaaaa Initial application</code></pre><p>This is our <strong>messy history</strong>.</p><hr><h1>5. Squash the 5 Commits</h1><p>Run:</p><pre><code class="language-bash">git rebase -i HEAD~5</code></pre><p>Git opens:</p><pre><code class="language-text">pick 1111111 Add login page
pick 2222222 Add username validation
pick 3333333 Add password validation
pick 4444444 Fix login error handling
pick 5555555 Add login logging</code></pre><p>Change to:</p><pre><code class="language-text">pick 1111111 Add login page
squash 2222222 Add username validation
squash 3333333 Add password validation
squash 4444444 Fix login error handling
squash 5555555 Add login logging</code></pre><p>Save and exit.</p><p>Git will ask you to combine commit messages.</p><p>You can replace them with:</p><pre><code class="language-text">Add login feature</code></pre><p>Now:</p><pre><code class="language-bash">git log --oneline</code></pre><p>You should see:</p><pre><code class="language-text">xxxxxxx Add login feature
aaaaaaa Initial application</code></pre><h3>Result</h3><pre><code class="language-text">BEFORE

Initial
  |
  +-- Add login page
  +-- Add username validation
  +-- Add password validation
  +-- Fix login error handling
  +-- Add login logging


AFTER

Initial
  |
  +-- Add login feature</code></pre><hr><h1>6. HANDS-ON LAB 2 — Squash Only Some Commits</h1><p>This is more realistic.</p><p>Create commits:</p><pre><code class="language-bash">echo "Feature A" &gt;&gt; app.txt
git add .
git commit -m "Add feature A"</code></pre><pre><code class="language-bash">echo "Feature B" &gt;&gt; app.txt
git add .
git commit -m "Add feature B"</code></pre><pre><code class="language-bash">echo "Bug fix" &gt;&gt; app.txt
git add .
git commit -m "Fix feature B"</code></pre><pre><code class="language-bash">echo "Feature C" &gt;&gt; app.txt
git add .
git commit -m "Add feature C"</code></pre><p>Check:</p><pre><code class="language-bash">git log --oneline</code></pre><p>Suppose:</p><pre><code class="language-text">4444 Add feature C
3333 Fix feature B
2222 Add feature B
1111 Add feature A
aaaa Initial</code></pre><p>You want:</p><pre><code class="language-text">Add feature A
Add feature B
Add feature C</code></pre><p>So you need to combine:</p><pre><code class="language-text">Add feature B
Fix feature B</code></pre><p>Run:</p><pre><code class="language-bash">git rebase -i HEAD~4</code></pre><p>Change:</p><pre><code class="language-text">pick 1111 Add feature A
pick 2222 Add feature B
pick 3333 Fix feature B
pick 4444 Add feature C</code></pre><p>to:</p><pre><code class="language-text">pick 1111 Add feature A
pick 2222 Add feature B
squash 3333 Fix feature B
pick 4444 Add feature C</code></pre><p>Result:</p><pre><code class="language-text">Add feature A
Add feature B
Add feature C</code></pre><hr><h1>7. HANDS-ON LAB 3 — <code inline="">fixup</code> vs <code inline="">squash</code></h1><p>This is important for interviews.</p><p>You can use:</p><pre><code class="language-text">squash</code></pre><p>or:</p><pre><code class="language-text">fixup</code></pre><h3>Squash</h3><pre><code class="language-text">pick A Add login
squash B Fix login</code></pre><p>Git combines the commits <strong>and asks you to edit the commit message</strong>.</p><h3>Fixup</h3><pre><code class="language-text">pick A Add login
fixup B Fix login</code></pre><p>Git combines the commits but <strong>discards the second commit's message</strong>.</p><p>So:</p><pre><code class="language-text">squash → combine + edit messages
fixup  → combine + discard message</code></pre><h3>Example</h3><pre><code class="language-bash">git rebase -i HEAD~3</code></pre><p>Change:</p><pre><code class="language-text">pick abc Add login
pick def Fix login
pick ghi Fix typo</code></pre><p>to:</p><pre><code class="language-text">pick abc Add login
fixup def Fix login
fixup ghi Fix typo</code></pre><p>Result:</p><pre><code class="language-text">Add login</code></pre><p>This is very useful when you have lots of:</p><pre><code class="language-text">fix typo
fix again
small fix
another fix</code></pre><p>commits.</p><hr><h1>8. HANDS-ON LAB 4 — Reorder + Squash</h1><p>Interactive rebase can do more than squash.</p><p>Suppose:</p><pre><code class="language-text">pick A Add login
pick B Add logging
pick C Fix login
pick D Add validation</code></pre><p>You can reorder:</p><pre><code class="language-text">pick A Add login
pick C Fix login
pick D Add validation
pick B Add logging</code></pre><p>Or:</p><pre><code class="language-text">pick A Add login
squash C Fix login
pick D Add validation
pick B Add logging</code></pre><p>Git will replay the commits according to the new order.</p><h3>Commands available during interactive rebase</h3><p>Common options:</p><pre><code class="language-text">pick
reword
edit
squash
fixup
drop</code></pre><p>Meaning:</p>
Option | Meaning
-- | --
pick | Keep commit
reword | Change commit message
edit | Stop and modify commit
squash | Combine with previous commit + edit message
fixup | Combine with previous commit, discard message
drop | Remove commit

<hr><h1>9. HANDS-ON LAB 5 — Remove a Commit</h1><p>Suppose:</p><pre><code class="language-text">A Initial
B Add login
C Add password
D Debug code accidentally committed
E Add validation</code></pre><p>You realize <code inline="">D</code> should never have been committed.</p><p>Run:</p><pre><code class="language-bash">git rebase -i HEAD~4</code></pre><p>Change:</p><pre><code class="language-text">pick B Add login
pick C Add password
pick D Debug code
pick E Add validation</code></pre><p>to:</p><pre><code class="language-text">pick B Add login
pick C Add password
drop D Debug code
pick E Add validation</code></pre><p>Now Git removes that commit from history.</p><hr><h1>10. HANDS-ON LAB 6 — Change Commit Message</h1><p>Suppose:</p><pre><code class="language-text">abc123 Add logn feature</code></pre><p>You want:</p><pre><code class="language-text">Add login feature</code></pre><p>Run:</p><pre><code class="language-bash">git rebase -i HEAD~3</code></pre><p>Change:</p><pre><code class="language-text">pick abc123 Add logn feature</code></pre><p>to:</p><pre><code class="language-text">reword abc123 Add logn feature</code></pre><p>Git will ask for the new message.</p><p>Enter:</p><pre><code class="language-text">Add login feature</code></pre><hr><h1>11. HANDS-ON LAB 7 — Squash Before Pull Request</h1><p>This is the <strong>real-world DevOps workflow</strong> you should remember.</p><p>You create:</p><pre><code class="language-text">feature/payment</code></pre><p>During development:</p><pre><code class="language-text">Add payment API
Fix API
Fix validation
Fix typo
Fix API again
Update logging
Final fix</code></pre><p>Before creating the PR:</p><pre><code class="language-bash">git checkout feature/payment</code></pre><p>Check:</p><pre><code class="language-bash">git log --oneline</code></pre><p>Suppose you have 7 commits.</p><p>Run:</p><pre><code class="language-bash">git rebase -i HEAD~7</code></pre><p>Make:</p><pre><code class="language-text">pick   Add payment API
squash Fix API
squash Fix validation
squash Fix typo
squash Fix API again
squash Update logging
squash Final fix</code></pre><p>Final history:</p><pre><code class="language-text">Add payment feature</code></pre><p>Then push:</p><pre><code class="language-bash">git push --force-with-lease origin feature/payment</code></pre><h3>Why force-with-lease?</h3><p>Because interactive rebase <strong>rewrites commit history</strong>, so the remote branch may no longer match your local branch.</p><p>Prefer:</p><pre><code class="language-bash">git push --force-with-lease</code></pre><p>over:</p><pre><code class="language-bash">git push --force</code></pre><p>because <code inline="">--force-with-lease</code> provides a safety check against overwriting unexpected remote changes.</p><hr><h1>12. What Happens Internally?</h1><p>Suppose:</p><pre><code class="language-text">A---B---C---D</code></pre><p>You squash:</p><pre><code class="language-text">C + D</code></pre><p>Git doesn't literally modify the old commits.</p><p>Instead, Git creates a <strong>new commit</strong> representing the combined result.</p><p>Conceptually:</p><pre><code class="language-text">Before:

A---B---C---D


After:

A---B---E
       |
       E = C + D</code></pre><p>That's why the commit hash changes.</p><hr><h1>13. Very Important: Squash Changes History</h1><p>Before:</p><pre><code class="language-text">A---B---C---D</code></pre><p>After:</p><pre><code class="language-text">A---B---E</code></pre><p><code inline="">C</code> and <code inline="">D</code> are no longer part of the visible branch history.</p><p>Therefore, be careful when squashing a <strong>shared branch</strong>.</p><h3>Good candidate</h3><pre><code class="language-text">feature/my-login</code></pre><p>Your own feature branch.</p><h3>Bad candidate</h3><pre><code class="language-text">main</code></pre><p>or a shared branch that other developers have already based work on.</p><hr><h1>14. Squash Merge vs Interactive Rebase</h1><p>You'll hear another term:</p><p><strong>Squash and merge</strong></p><p>For example, GitHub/GitLab may provide:</p><pre><code class="language-text">Create a merge commit
Squash and merge
Rebase and merge</code></pre><h3>Squash and merge</h3><p>The platform takes all PR commits:</p><pre><code class="language-text">A
B
C
D</code></pre><p>and puts them into one commit on the target branch:</p><pre><code class="language-text">E</code></pre><p>You don't necessarily need to run:</p><pre><code class="language-bash">git rebase -i</code></pre><p>yourself.</p><hr><h1>15. Interview Scenario</h1><h3>Interviewer:</h3><blockquote><p>Developer has 15 commits in his feature branch: 10 fixes, 3 typos, and 2 actual feature commits. Before merging to main, what would you do?</p></blockquote><h3>Answer:</h3><blockquote><p>I would clean up the feature branch using interactive rebase and squash the unnecessary fix commits into meaningful commits. For example, <code inline="">git rebase -i HEAD~15</code>. I would use <code inline="">squash</code> or <code inline="">fixup</code>, verify the final history, and push using <code inline="">--force-with-lease</code> if the branch was already pushed.</p></blockquote><hr><h1>16. Another Interview Scenario</h1><h3>Q: What is the difference between squash and merge?</h3><p><strong>Squash:</strong></p><pre><code class="language-text">A---B---C---D
        \
         feature commits

↓

A---E</code></pre><p>Multiple commits become one.</p><p><strong>Merge:</strong></p><pre><code class="language-text">A---B---C-------M
     \         /
      D---E---F</code></pre><p>The branch history is preserved and a merge commit <code inline="">M</code> is created.</p><hr><h1>17. Your Git Practice Cheat Sheet</h1><pre><code class="language-bash"># View history
git log --oneline --graph --all

# Interactive rebase
git rebase -i HEAD~3

# Keep commit
pick

# Change message
reword

# Modify commit
edit

# Combine commits + edit message
squash

# Combine commits + discard message
fixup

# Remove commit
drop

# Continue after conflict
git add .
git rebase --continue

# Cancel rebase
git rebase --abort

# Push rewritten history safely
git push --force-with-lease</code></pre><h2>🧠 Remember this</h2><pre><code class="language-text">PICK    → Keep
REWORD  → Change message
EDIT    → Modify commit
SQUASH  → Combine + edit message
FIXUP   → Combine + discard message
DROP    → Remove</code></pre><h3>The one-line interview answer</h3><blockquote><p><strong>Squashing combines multiple commits into one, usually to clean up a feature branch before merging it. The common way to do it is <code inline="">git rebase -i</code>, using <code inline="">squash</code> or <code inline="">fixup</code>.</strong></p></blockquote></body></html><!--EndFragment-->
</body>
</html>