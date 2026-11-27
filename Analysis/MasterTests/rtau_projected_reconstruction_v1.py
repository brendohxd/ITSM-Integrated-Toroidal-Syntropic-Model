"""Static linear Neumann construction; operator callbacks need certified bounds.

No background evaluator, evolution projection, action selection or model dispatch.
"""
from fractions import Fraction


def reference_multiplier(n):
    assert isinstance(n,int)
    return -Fraction(8400,4951) if n==0 else 1/(n*n+Fraction(17,16))


def reference_polynomial(coefficients):
    """Apply the all-mode reference to the supplied Fourier polynomial, no cutoff."""
    return {n:reference_multiplier(n)*a for n,a in coefficients.items()}


def neumann_sum(reference_apply,perturbation_apply,source,terms):
    assert terms>=1
    term=reference_apply(source);total=term
    for _ in range(1,terms):
        term=-reference_apply(perturbation_apply(term));total=total+term
    return total


def joint_sum(base_apply,source,clock_gradient_source,clock_gradient_trace,feedback,terms):
    assert terms>=1
    term=base_apply(source-feedback(clock_gradient_source));total=term
    for _ in range(1,terms):
        term=-base_apply(feedback(clock_gradient_trace(term)));total=total+term
    return total


def iteration_error(q,terms,first_norm,oracle_errors=()):
    q=Fraction(q);first_norm=Fraction(first_norm)
    assert 0<=q<1 and terms>=1 and first_norm>=0
    errors=list(map(Fraction,oracle_errors))
    assert not errors or len(errors)==terms
    assert all(e>=0 for e in errors)
    return q**terms*first_norm/(1-q)+sum((q**(terms-1-j)*e for j,e in enumerate(errors)),Fraction())


def required_terms(q,relative_tail):
    q=Fraction(q);relative_tail=Fraction(relative_tail)
    assert 0<=q<1 and relative_tail>0
    n=1
    while iteration_error(q,n,1)>relative_tail:n+=1
    return n
