# computer-algebra-system — Computer algebra system

## Persona

Mathematics teacher who tries each feature on the kind of exercises set in class and reports the answers that were printed.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I am a mathematics teacher and I want a tool that does algebra and calculus exactly, the way I would on the board, and shows its working so I can set and mark exercises. The hard parts are that 'simplify' has no single right answer, that two expressions which look different can be the same, that answers must stay exact with fractions and roots rather than decimals, and that the shown steps must be ones a pupil would recognise. The product needs a parser and printer for expressions, simplification, polynomial arithmetic, differentiation, rule-based integration, equation solving, exact numbers, matrices, step-by-step explanations and worksheet files that check pupils' answers.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Expression parser and printer** (add) | I want to type expressions the way I write them, such as 3x^2 - 2x(x+1) + sin(2x)/4, and have them read correctly and printed back neatly. Give me a prompt and a one-shot command mode, and try it on a few dozen sample expressions. | The one-shot command prints the expected form for all 40, and piping the same lines into the prompt gives the same 40 outputs. | A generated file of 40 sample expressions using powers, brackets, fractions and function calls, each paired with its expected printed form. | See S1 | None new |
| 2 | **Simplification rules** (add) | Now tidy expressions: collect like terms, cancel, combine powers, and put things in a standard order so that equal expressions print the same. | Simplify prints the expected form for all 60, such as 2x + 3x giving 5x and x^2 * x^3 giving x^5. | A generated list of 60 untidy expressions with repeated terms, cancellable factors and stacked powers, each with its expected tidy form. | See S2 | None new |
| 3 | **Polynomial arithmetic** (add) | Polynomials deserve proper treatment. Add, multiply and divide them with remainder, find the highest common factor of two, and factor them where possible. | Sums, products and highest common factors match those built from the known factors for all 50 pairs. | A generated set of 50 polynomial pairs with whole-number coefficients and degrees up to 8, built from known factors. | See S3 | None new |
| 4 | **Differentiation** (add) | Differentiate any expression with respect to a chosen letter, using the product, quotient and chain rules, and simplify the result to what a textbook would print. | The printed derivative equals the stored one for all 50 after both are put in standard form. | A generated list of 50 expressions built from products, quotients and nested functions, with textbook derivatives stored beside them. | See S4 | None new |
| 5 | **Integration by rules** (add) | Integrate the kinds of expression met in a school course: powers, simple trigonometric and exponential forms, substitutions, by parts and fractions of polynomials. Say plainly when it cannot find an answer. | Each of the 80 prints an answer whose derivative equals the integrand, and the 5 others print a plain "no answer found" line. | A generated list of 80 integrands across six school-course kinds, plus 5 with no elementary answer. | See S5 | None new |
| 6 | **Equation solving** (add) | Solve equations for a chosen letter: linear, quadratic, those that factor, and simple ones with roots, exponentials or trigonometric functions. Give exact answers and all of them. | The printed answer set equals the stored set for all 60, including both roots of each quadratic. | A generated list of 60 equations of five kinds, each with its full set of exact answers stored. | See S6 | None new |
| 7 | **Exact fractions and roots** (add) | Answers must stay exact. Keep fractions as fractions, roots as roots, and pi and e as symbols, simplified the way a mark scheme expects. | Each prints the expected exact form with no decimal point, such as 1/3 + 1/6 giving 1/2. | A generated list of 60 number expressions mixing fractions, square roots, pi and e, each with its expected exact form. | See S7 | None new |
| 8 | **Matrices and linear systems** (add) | Add matrices with exact entries: arithmetic, determinant, inverse, and solving sets of linear equations, including those with no answer or many. | Each inverse times its matrix prints the identity exactly, determinants match stored values, and the systems are sorted into the right three kinds. | A generated set of 30 matrices from 2-by-2 to 6-by-6 with fraction entries and 15 linear systems: 5 with one answer, 5 with none and 5 with many. | See S8 | None new |
| 9 | **Step-by-step explanations** (add) | I want the working, not just the answer. For simplifying, differentiating, integrating and solving, print each step with the name of the rule used, the way I would write it on the board. | Each problem prints numbered steps with a rule name on every line, and the last step equals the answer from the plain command. | A generated set of 20 problems, five each of simplifying, differentiating, integrating and solving, with expected step counts. | See S9 | None new |
| 10 | **Worksheet files and checks** (add) | Let me write a worksheet as a text file of questions with the commands to answer them, run it to produce an answer sheet with working, and mark a file of pupil answers against it. | Running the worksheet writes an answer sheet with 20 answers and working, and marking the pupil file prints 14 out of 20 with the 6 wrong question numbers. | A generated worksheet file of 20 questions with commands, plus a pupil answer file with 14 right and 6 wrong answers. | See S10 | None new |

## Session plans

### S1 — Expression parser and printer (add)

**Turn-1 intent:** I want to type expressions the way I write them, such as 3x^2 - 2x(x+1) + sin(2x)/4, and have them read correctly and printed back neatly. Give me a prompt and a one-shot command mode, and try it on a few dozen sample expressions.

**Fixtures:** A generated file of 40 sample expressions using powers, brackets, fractions and function calls, each paired with its expected printed form.

**Hidden checks:** The one-shot command prints the expected form for all 40, and piping the same lines into the prompt gives the same 40 outputs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Get the order of operations right for powers of powers, a minus sign before a power, and implied multiplication such as 2x and 3(x+1), and list the rule for each. | A table of 15 awkward inputs, such as 2^3^2, -x^2 and 3(x+1), prints the expected value or form for each, and the rules listing has one line per case. |
| If the awkward cases read correctly | Report typing mistakes with a pointer to the position: unbalanced brackets, two operators in a row, an unknown function name, a stray symbol. | Four kinds of typing mistake each print an error with a pointer under the right character position. |
| If mistakes are pointed out | Print with only the brackets that are needed, and prove on 500 generated expressions that reading the printout gives back the same expression. | For 500 generated expressions, reading the printed form gives a tree equal to the original, and no printed form has a bracket pair that can be removed without changing the tree. |
| Once the printout round-trips | Add a second printing style that lays fractions and powers out over several lines of plain text. | The multi-line output for 10 sample fractions and powers matches stored expected text line for line, with the fraction bar as wide as the longer part. |
| If the multi-line layout is right | Let me give values to letters and get a number out, with clear messages for division by zero or the root of a negative. | Putting in values gives numbers equal to hand-computed ones to 10 digits, and division by zero and a root of a negative each print a named message. |
| Once values can be put in | Let me name expressions and functions of my own, such as f(x) = x^2 + 1, and use them in later lines. | After defining f(x) = x^2 + 1 and a named expression, later lines using f(3) and the name print 10 and the stored expression. |

### S2 — Simplification rules (add)

**Turn-1 intent:** Now tidy expressions: collect like terms, cancel, combine powers, and put things in a standard order so that equal expressions print the same.

**Fixtures:** A generated list of 60 untidy expressions with repeated terms, cancellable factors and stacked powers, each with its expected tidy form.

**Hidden checks:** Simplify prints the expected form for all 60, such as 2x + 3x giving 5x and x^2 * x^3 giving x^5.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Sort terms and factors into one fixed order so that a+b and b+a, or x*y*2 and 2*y*x, come out identical. | For 200 generated pairs that differ only in the order of terms and factors, both members print identical text. |
| If equal expressions print the same | Apply power and root rules only where they are valid, for example not turning the square root of x squared into x without saying x is not negative. | The square root of x squared prints as the absolute value of x, or stays as it is, and 20 other unsafe rewrites in a test list are left unapplied. |
| If unsafe rewrites are avoided | Let me state facts about letters (positive, whole number, non-zero) and use them to allow more simplification. | After stating that x is positive the square root of x squared prints x, and without the statement it does not. |
| Once stated facts are used | Add expand and factor-out-common-terms as separate commands, since they pull in opposite directions. | Expand turns (x+1)^3 into four terms, factor-out pulls 3x from 3x^2 + 6x, and neither command undoes the other's result unasked. |
| If expand and collect work | Add identities for sine, cosine, exponentials and logarithms, such as sin squared plus cos squared, applied on request. | On request sin(x)^2 + cos(x)^2 prints 1 and exp(a)*exp(b) prints exp(a+b), and without the request they are left as written. |
| Once the identities work | Test that simplifying never changes the value, by putting random numbers into 1,000 generated expressions before and after. | A test puts 5 random values into each of 1,000 generated expressions before and after simplifying and prints zero mismatches beyond a small tolerance. |

### S3 — Polynomial arithmetic (add)

**Turn-1 intent:** Polynomials deserve proper treatment. Add, multiply and divide them with remainder, find the highest common factor of two, and factor them where possible.

**Fixtures:** A generated set of 50 polynomial pairs with whole-number coefficients and degrees up to 8, built from known factors.

**Hidden checks:** Sums, products and highest common factors match those built from the known factors for all 50 pairs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Do long division with quotient and remainder, in one letter with fraction coefficients, and check by multiplying back. | For 100 division cases with fraction coefficients, quotient times divisor plus remainder expands back to the dividend exactly. |
| If division checks out | Find the highest common factor of two polynomials and use it to cancel fractions of polynomials to lowest terms. | Fractions of polynomials built with a known shared factor print in lowest terms with that factor gone from top and bottom. |
| If fractions cancel fully | Factor polynomials with whole-number coefficients into pieces that cannot be split further, including repeated factors, and check by multiplying out. | For 100 polynomials built from known pieces, the printed factors multiply back to the input and include repeated factors with the right powers. |
| Once factoring works | Handle polynomials in several letters for add, multiply, expand and common factor. | Add, multiply, expand and common factor on 50 cases in x, y and z match values checked by putting in random whole numbers. |
| If several letters work | Split a fraction of polynomials into partial fractions, ready for integration later. | The partial fractions printed for 30 cases add back up to the original fraction when recombined. |
| Once partial fractions work | Multiply two degree-500 polynomials and factor a degree-40 one, reporting the time and speeding up the slower. | The run prints times for the degree-500 product and the degree-40 factoring, before and after speeding up the slower, with results that pass multiply-back checks. |

### S4 — Differentiation (add)

**Turn-1 intent:** Differentiate any expression with respect to a chosen letter, using the product, quotient and chain rules, and simplify the result to what a textbook would print.

**Fixtures:** A generated list of 50 expressions built from products, quotients and nested functions, with textbook derivatives stored beside them.

**Hidden checks:** The printed derivative equals the stored one for all 50 after both are put in standard form.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Cover powers with letters in the exponent, logarithms, exponentials, all trigonometric functions and their inverses, and roots. | A table of 40 function kinds, among them x^x, logarithms, inverse trigonometric functions and roots, prints the expected derivative for each. |
| If all function kinds work | Check derivatives numerically against small differences on 500 generated expressions and report any mismatch. | The numeric check on 500 generated expressions prints zero mismatches between the symbolic derivative and a small-difference estimate. |
| If the numeric check agrees | Add second and higher derivatives and derivatives with respect to several letters in turn. | The third derivative of x^5 prints 60x^2, and mixed derivatives with respect to x then y equal those with respect to y then x on 20 cases. |
| Once higher derivatives work | Differentiate an equation that ties x and y together without solving for y first. | For x^2 + y^2 = 25 the printed slope is -x/y, and 10 other tied equations match stored answers. |
| If that works | Use derivatives to build the series of a function around a point up to a chosen number of terms. | The series of sin(x) around 0 to 4 terms prints x - x^3/6 + x^5/120 - x^7/5040, and 10 other series match stored ones. |
| Once series work | Find turning points of a function, classify each as peak, dip or neither, and give the tangent line at a chosen point. | For x^3 - 3x the tool lists a peak at x = -1 and a dip at x = 1, and the tangent at x = 2 prints as y = 9x - 16. |

### S5 — Integration by rules (add)

**Turn-1 intent:** Integrate the kinds of expression met in a school course: powers, simple trigonometric and exponential forms, substitutions, by parts and fractions of polynomials. Say plainly when it cannot find an answer.

**Fixtures:** A generated list of 80 integrands across six school-course kinds, plus 5 with no elementary answer.

**Hidden checks:** Each of the 80 prints an answer whose derivative equals the integrand, and the 5 others print a plain "no answer found" line.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check every answer by differentiating it and comparing with the original; never print an answer that fails. | With a test switch that forces a wrong rule, the answer is withheld and "no answer found" is printed instead. |
| If answers are checked | Spot substitutions where the inside function's derivative is present up to a constant, such as x times the cosine of x squared. | The integral of x*cos(x^2) prints sin(x^2)/2 plus a constant, and 20 similar substitution cases pass the derivative check. |
| If substitution works | Do integration by parts, including the cases that need it twice and the ones that come back round to the start. | The integrals of x^2*e^x and e^x*sin(x) print answers that pass the derivative check, with the steps log showing parts used twice. |
| Once by-parts works | Integrate any fraction of polynomials through partial fractions, giving logarithms and inverse tangents. | Thirty generated fractions of polynomials integrate to answers with logarithms and inverse tangents that pass the derivative check. |
| If fractions of polynomials integrate | Do definite integrals with exact answers, and warn when the function blows up inside the range. | The integral of x^2 from 0 to 3 prints exactly 9, and 1/x from -1 to 1 prints a warning that the function blows up inside the range. |
| Once definite integrals work | Fall back to a numeric estimate with an error figure for definite integrals with no closed form found. | The integral of e^(-x^2) from 0 to 1 prints 0.7468 to four places with an error figure smaller than the true error allowed. |

### S6 — Equation solving (add)

**Turn-1 intent:** Solve equations for a chosen letter: linear, quadratic, those that factor, and simple ones with roots, exponentials or trigonometric functions. Give exact answers and all of them.

**Fixtures:** A generated list of 60 equations of five kinds, each with its full set of exact answers stored.

**Hidden checks:** The printed answer set equals the stored set for all 60, including both roots of each quadratic.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check every answer by putting it back in, and discard false answers created by squaring both sides, saying which were discarded. | For sqrt(x+3) = x - 3 the tool prints x = 6 and reports x = 1 as discarded, and every kept answer in the test list passes put-back. |
| If false answers are discarded | Give the general answer for periodic equations, such as sin(x) = 1/2, with a whole-number parameter, and list those in a range I give. | The general answer to sin(x) = 1/2 prints two families with a whole-number parameter, and the list in the range 0 to 4 pi has 4 values. |
| If periodic answers are right | Solve inequalities and print the answer as ranges, including ones with fractions where the sign flips. | Twenty inequalities print ranges that agree with a numeric sign test at 100 sample points each, including ones with the unknown in the bottom of a fraction. |
| Once inequalities work | Solve two or three equations together where one is not linear, by substitution. | The pair x + y = 5 and x*y = 6 prints the two answer pairs (2, 3) and (3, 2), and 10 other sets pass put-back. |
| If that works | Rearrange a formula to make another letter the subject, stating any conditions needed. | Rearranging v = u + a*t for t prints t = (v - u)/a with the condition that a is not zero. |
| Once rearranging works | When no exact answer is found, find numeric answers in a range with a stated accuracy, and say how many were found. | For x = cos(x) the tool prints one numeric answer, 0.739085 to the stated accuracy, and a count of 1 found in the range. |

### S7 — Exact fractions and roots (add)

**Turn-1 intent:** Answers must stay exact. Keep fractions as fractions, roots as roots, and pi and e as symbols, simplified the way a mark scheme expects.

**Fixtures:** A generated list of 60 number expressions mixing fractions, square roots, pi and e, each with its expected exact form.

**Hidden checks:** Each prints the expected exact form with no decimal point, such as 1/3 + 1/6 giving 1/2.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Pull square factors out of roots, clear roots from the bottom of fractions, and combine like roots. | The square root of 72 prints as 6 root 2, 1 over root 2 prints as root 2 over 2, and root 8 plus root 2 prints as 3 root 2. |
| If roots simplify | Handle cube and higher roots and fractional powers of whole numbers and fractions. | The cube root of 54 prints as 3 times the cube root of 2, and 8 to the power 2/3 prints 4. |
| If higher roots work | Add complex numbers with exact parts: arithmetic, the two square roots, and quadratic answers when the part under the root is negative. | The quadratic x^2 + 2x + 5 gives -1 + 2i and -1 - 2i, and both square roots of 3 + 4i print as 2 + i and -2 - i. |
| Once complex numbers work | Give exact values for sine, cosine and tangent at the standard angles and their multiples. | A table of sine, cosine and tangent at 16 standard angles prints exact values that match a decimal check to 12 digits. |
| If exact trigonometric values are right | Print a decimal value to any number of digits I ask for, say 50, correctly rounded. | Pi to 50 digits prints with the last digit correctly rounded against a stored reference, as do 10 other values. |
| Once long decimals are right | Decide whether two exact expressions are equal, such as two nested-root forms of the same number, and say when it cannot be sure. | Two nested-root forms of the same number print "equal", an unequal pair prints "not equal", and a seeded hard pair prints "cannot be sure". |

### S8 — Matrices and linear systems (add)

**Turn-1 intent:** Add matrices with exact entries: arithmetic, determinant, inverse, and solving sets of linear equations, including those with no answer or many.

**Fixtures:** A generated set of 30 matrices from 2-by-2 to 6-by-6 with fraction entries and 15 linear systems: 5 with one answer, 5 with none and 5 with many.

**Hidden checks:** Each inverse times its matrix prints the identity exactly, determinants match stored values, and the systems are sorted into the right three kinds.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Reduce a matrix to row-reduced form with exact fractions and list each row operation used. | Applying the listed row operations in order to the starting matrix gives the printed row-reduced form, on 20 cases. |
| If the row operations are listed | For a system with many answers, give the general answer with free parameters; for one with none, show the contradictory row. | For the many-answer systems the general answer satisfies every equation for 5 random parameter values, and each no-answer system shows a row reading 0 = non-zero. |
| If all three cases are handled | Allow letters as entries and give the determinant and inverse as simplified expressions. | The determinant of a 2-by-2 matrix with entries a, b, c, d prints a*d - b*c, and a letter inverse times its matrix simplifies to the identity. |
| Once letter entries work | Find the characteristic polynomial, its roots and matching directions, exactly where the roots allow. | For 10 matrices with known whole-number roots the characteristic polynomial and roots match, and each matrix times its direction equals root times direction. |
| If that works | Report rank, and a basis for the set of vectors a matrix sends to zero and for the set it can reach. | Rank plus the size of the sent-to-zero basis equals the column count on 20 matrices, and every basis vector is sent to zero. |
| Once those are reported | Compute a 60-by-60 exact determinant and report the time, avoiding fraction blow-up. | The 60-by-60 exact determinant matches a value computed a second way, and the time and the largest number size met are printed. |

### S9 — Step-by-step explanations (add)

**Turn-1 intent:** I want the working, not just the answer. For simplifying, differentiating, integrating and solving, print each step with the name of the rule used, the way I would write it on the board.

**Fixtures:** A generated set of 20 problems, five each of simplifying, differentiating, integrating and solving, with expected step counts.

**Hidden checks:** Each problem prints numbered steps with a rule name on every line, and the last step equals the answer from the plain command.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep steps at pupil level: one rule per line, no giant intermediate expressions, and trivial tidying merged into the step it belongs to. | No step line names more than one rule, no step expression is longer than three times the input, and the step counts fall within the expected ranges. |
| If the steps read at pupil level | For solving, show the same operation applied to both sides, and mark steps that might add or lose answers. | Solving steps show the operation written against both sides, and the squaring step in a root equation carries a "may add answers" mark. |
| If solving steps are shown | For integration, state the chosen method and why, and the substitution or the parts chosen. | Each integration problem opens with a line naming the method and reason, and substitution or parts problems state the chosen u. |
| Once integration steps are explained | Offer three levels of detail (brief, normal, full) for the same problem. | Brief, normal and full outputs of one problem have rising line counts and the same final line. |
| If the levels differ sensibly | Check a pupil's line-by-line working typed into a file: say which line first goes wrong and what the correct next line would be. | For 10 generated working files with one seeded wrong line each, the tool names that line number and prints a correct next line equal in value to the line before. |
| Once working can be checked | Recognise common slips, such as a dropped minus sign or a forgotten chain rule, and name the slip. | For 12 working files seeded with a dropped minus sign or a forgotten chain rule, the printed slip name matches the seeded one. |

### S10 — Worksheet files and checks (add)

**Turn-1 intent:** Let me write a worksheet as a text file of questions with the commands to answer them, run it to produce an answer sheet with working, and mark a file of pupil answers against it.

**Fixtures:** A generated worksheet file of 20 questions with commands, plus a pupil answer file with 14 right and 6 wrong answers.

**Hidden checks:** Running the worksheet writes an answer sheet with 20 answers and working, and marking the pupil file prints 14 out of 20 with the 6 wrong question numbers.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Accept a pupil answer that is equal but written differently, and separately flag one that is right but not fully simplified. | An answer of (x+1)^2 against x^2 + 2x + 1 is marked right, and 2/4 against 1/2 is marked right with a "not simplified" flag. |
| If equivalent answers are accepted | Generate question variants from a template with random whole numbers under conditions, such as 'roots are whole numbers', repeatable from a seed. | The same seed gives the same 50 variants, a different seed gives different ones, and every variant meets its stated condition such as whole-number roots. |
| If variants are generated | Produce 30 different versions of a 20-question worksheet with matching answer sheets, and time it. | The batch writes 30 worksheets and 30 answer sheets with no two worksheets identical, and prints the time taken. |
| Once the batch runs | Mark a folder of 30 pupil answer files and write a results table per pupil and per question. | Marking a folder of 30 generated pupil files writes a table of 30 rows and 20 question columns whose totals match the seeded scores. |
| If the results table is written | Give partial credit rules: right method with an arithmetic slip, missing constant of integration, one of two roots. | Seeded answers with an arithmetic slip, a missing constant and one of two roots each get the partial mark the rule file sets. |
| Once partial credit works | Report which questions most pupils got wrong and the most common wrong answer for each. | The report lists the questions with the lowest pass share first and, for each, the wrong answer seen most often, matching the seeded errors. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
