"""Blackflow Folia. Pen drawings in font coordinates, y up, 1000 units/em.

Each open spline is a pen gesture. Rotate the nib towards the top right,
ease pressure at the ends, then unite the swept contours into a CFF outline.
"""
from math import sin, pi
from fontTools import agl
from fontTools.pens.recordingPen import RecordingPen
from fontTools.svgLib.path import parse_path
import pathops


def trace(s):
  rec = RecordingPen()
  parse_path(s, rec)
  for kind, args in rec.value:
    pts = [complex(x, y) for x, y in args]
    if kind == "lineTo":
      v = (pts[0] - start) / 3
      yield start, start + v, start + 2*v, pts[0]
    elif kind == "curveTo":
      yield start, *pts
    elif kind == "qCurveTo":
      ctrl, end = pts
      yield start, (start + 2*ctrl)/3, (end + 2*ctrl)/3, end
    if pts:
      start = pts[-1]


def xy(point):
  return (point.real, point.imag)


def gesture(s, weight=1., head=.46, tail=.32):
  """Interpolate the two nib edges separately, including at a loop's crossing."""
  pieces = list(trace(s))
  lengths = [sum(abs(q - p) for p, q in zip(c, c[1:])) for c in pieces]
  total = sum(lengths)
  dist = 0
  edges = [[], []]
  for (a,b,c,d), length in zip(pieces, lengths):
    def edge(t, sign):
      u = 1-t
      z = u**3*a + 3*u**2*t*b + 3*u*t**2*c + t**3*d
      v = u*u*(b-a) + 2*u*t*(c-b) + t*t*(d-c)
      n = 1j * v / (abs(v) or 1.)
      # Wide strokes descend. Thin hairlines climb towards the right.
      broad = n.real*.894 + n.imag*.448
      radius = (12.2 + 22.3*broad*broad) * weight
      r = dist + length*t
      start = min(1, r/94)
      end = min(1, (total-r)/108)
      pressure = (head+(1-head)*start*(2-start)) * (tail+(1-tail)*end*(2-end))
      radius *= pressure * (.965+.044*sin(3.5*pi*r/total))
      return z + sign*n*radius

    # Fit cubic Hermite intervals to the swept edge; split until sub-unit error.
    def fit(t1, t2, side, depth=0):
      q0, q3 = edge(t1, side), edge(t2, side)
      dt = (t2-t1)*.0001
      q1 = q0 + (edge(t1+dt, side)-q0) / .0003
      q2 = q3 + (edge(t2-dt, side)-q3) / .0003
      for t in (.25, .5, .75):
        u = 1-t
        z = u**3*q0+3*u*u*t*q1+3*u*t*t*q2+t**3*q3
        if depth < 6 and abs(z-edge(t1*u+t2*t, side)) > .85:
          mid = (t1+t2)*.5
          fit(t1, mid, side, depth+1)
          fit(mid, t2, side, depth+1)
          return
      edges[side == 1].append((q0,q1,q2,q3))

    for side in (-1,1):
      fit(0., 1., side)
    dist += length

  p = pathops.Path()
  pen = p.getPen()
  curves = edges[0] + [seg[::-1] for seg in reversed(edges[1])]
  pen.moveTo(xy(curves[0][0]))
  prev = curves[0][0]
  for i, (z,a,b,c) in enumerate(curves):
    if i == len(edges[0]):
      v = (z-prev)*.29j
      pen.curveTo(xy(prev-v), xy(z-v), xy(z))
    elif abs(z-prev) > .01:
      pen.lineTo(xy(z))
    pen.curveTo(xy(a),xy(b),xy(c))
    prev = c
  z = curves[0][0]
  v = (z-prev)*.29j
  pen.curveTo(xy(prev-v), xy(z-v), xy(z))
  pen.closePath()
  return p


def drawing(strokes):
  ink = pathops.Path()
  for s in strokes:
    if isinstance(s, str):
      s = (s,)
    if s[0].startswith("!"):
      piece = pathops.Path()
      parse_path(s[0][1:], piece.getPen())
      if piece.clockwise:
        piece.reverse()
    else:
      piece = gesture(*s)
    ink.addPath(piece)
  pen = RecordingPen()
  pathops.simplify(ink).draw(pen)
  return pen


def dot(x,y,r=1):
  """A small pen-cut lozenge, a little taller on the right."""
  def at(a,b):
    return f"{x+r*a:g} {y+r*b:g} "
  return ("!M"+at(-38,-3)+"C"+at(-25,10)+at(-9,30)+at(5,48)+
          "Q"+at(21,23)+at(38,8)+"Q"+at(16,-16)+at(-5,-42)+
          "Q"+at(-23,-20)+at(-38,-3)+"Z")


def letters():
  # Low, uneven bowls, with the repeated arches and tall knotted stems of a herbarium.
  bowl = "M346 285 C264 411 49 307 61 138 C69 19 204 -32 327 129"
  asc = "M86 15 C103 187 64 527 134 654 C191 755 279 688 222 576 C198 531 134 491 81 475"
  tail = "M345 349 C315 188 291 -84 374 53 Q392 79 404 96"
  eye = "M256 328 C151 374 49 262 64 138 C87 -42 369 -2 363 201 C361 281 308 339 229 339"
  hshape = "M85 137 C114 296 221 367 302 321 C389 271 272 -20 385 31 Q405 40 426 79"
  yield "a", 445, [bowl,tail]
  yield "b", 452, [asc, "M91 198 C140 367 350 388 377 235 C410 54 177 -47 85 64"]
  yield "c", 393, ["M275 257 C337 189 371 348 245 335 Q187 335 136 296 C25 210 42 47 162 21 Q255 1 356 113"]
  yield "d", 451, [bowl, "M415 70 C297 -81 312 142 345 372 C373 566 351 742 254 673 C189 627 244 511 344 450"]
  yield "e", 391, ["M63 148 C192 130 396 246 306 316 C240 368 96 306 70 193 C31 15 229 -44 354 99"]
  yield "f", 326, ["M38 -96 C139 -174 106 97 121 388 C132 638 194 765 300 679 C349 638 297 562 258 581",
                   ("M20 312 C94 327 211 324 300 346",.88,.9,.45)]
  yield "g", 445, [bowl, "M353 353 C295 145 408 -224 174 -215 C28 -210 19 -87 115 -80 C217 -74 316 -174 428 -103"]
  yield "h", 465, [asc, hshape]
  yield "i", 221, ["M35 289 Q118 391 99 276 C65 71 77 -61 192 82",dot(119,505)]
  yield "j", 245, ["M49 275 C194 481 155 146 141 1 C116 -242 14 -257 -31 -165 Q-48 -126 3 -106",dot(163,514)]
  yield "k", 430, [asc, "M86 132 Q237 314 347 351", "M181 227 C283 176 279 -67 408 66"]
  yield "l", 254, ["M43 416 C169 490 240 625 186 684 C133 745 83 624 86 467 C89 236 30 -114 226 76"]
  yield "m", 685, ["M35 298 C140 439 68 114 86 17",
                   "M87 132 C129 362 344 443 307 192 Q293 84 302 22",
                   "M303 144 C343 338 539 436 540 224 C540 129 502 -76 651 80"]
  yield "n", 464, ["M30 290 C151 455 67 106 86 15",hshape]
  yield "o", 423, [eye]
  yield "p", 450, ["M22 304 C151 453 64 -32 89 -203", "M97 180 C163 378 353 372 381 226 C409 79 222 -62 91 71"]
  yield "q", 443, [bowl,"M350 355 C308 243 330 -130 339 -211",("M226 -121 Q330 -75 416 -89",.85)]
  yield "r", 335, ["M32 281 C136 457 77 123 91 15",
                   "M92 122 C136 305 268 389 286 311 Q293 276 253 271"]
  yield "s", 354, ["M269 247 C377 333 174 399 95 290 C25 193 276 196 289 103 C300 18 121 -18 66 61 Q45 93 88 111"]
  yield "t", 309, [("M173 546 C125 287 40 -135 277 83",1,.34,.47),
                   ("M24 318 Q163 347 290 341",.87,.68,.3)]
  yield "u", 460, ["M31 290 Q125 392 99 263 C24 -111 279 3 343 232", "M356 347 Q279 -110 424 70"]
  yield "v", 419, ["M22 315 Q78 366 94 268 Q116 106 193 12", "M181 16 C315 144 410 402 305 345 Q276 330 282 291"]
  yield "w", 627, ["M21 318 Q81 373 90 269 C124 -53 208 -63 301 243",
                   "M308 289 C311 130 381 -133 539 145 C608 266 539 420 480 303"]
  yield "x", 416, ["M28 293 Q84 369 132 272 C183 164 271 -51 386 54",
                   ("M51 13 C156 94 257 301 364 339",.91,.87,.75)]
  yield "y", 455, ["M27 300 Q117 370 97 256 C46 -40 268 -28 343 220",
                   "M359 344 C321 77 327 -214 157 -212 C27 -211 38 -67 145 -107 Q285 -158 424 -102"]
  yield "z", 398, ["M47 288 C109 393 230 280 341 340", ("M342 339 Q162 125 49 12",1.15,.72,.82),
                   "M49 18 C200 112 324 -69 370 101",("M98 147 Q203 185 280 176",.63)]


  # Capitals share a dipped entry stroke; the fine stem is doubled only on a few letters.
  cap = ("M151 620 C127 473 154 2 91 26",1.12,.85,.42)
  sweep = ("M35 515 C-19 706 351 563 468 644",.99,.29,.54)
  upper = "M41 514 C9 720 559 631 448 418 C418 356 278 312 150 314"
  oval = "M323 614 C82 615 -24 155 201 40 C358 -40 553 92 550 365 C548 529 419 673 273 598"
  yield "A", 606, [
    "M22 52 C92 -123 221 405 289 616",
    "M230 549 C325 780 340 421 397 235 C426 140 462 -31 568 57",
    ("M88 224 C139 254 395 224 469 268",.95,.34,.6)]
  yield "B", 567, [cap, upper, "M214 317 C581 379 614 39 277 23 Q148 10 54 48"]
  yield "C", 573, [
    "M436 429 C566 457 523 677 315 611 C25 519 -80 1 265 16 C417 23 496 102 532 201",
    ("M479 492 Q410 494 436 429",.77,.54,.82)]
  yield "D", 629, [cap,"M37 513 C-10 681 553 695 550 357 C547 84 302 -48 53 47"]
  yield "E", 535, [
    "M399 491 C533 540 421 687 208 604 C52 543 43 322 313 345",
    "M311 346 C150 367 28 243 83 113 C149 -43 457 2 497 168"]
  yield "F", 494, [cap,sweep,("M49 288 C110 317 287 278 400 349",.95,.83,.36),
                   ("M39 11 Q144 48 227 24",.79,.55,.28)]
  yield "G", 619, [
    "M438 458 C632 541 409 705 229 576 C58 454 1 190 140 71 C220 2 367 3 470 160",
    "M280 224 Q447 263 588 264", "M484 246 C466 102 553 -100 418 -148 Q342 -174 286 -98"]
  yield "H", 656, [
    "M56 443 C232 536 193 717 118 651 C54 597 123 232 82 18",
    "M573 614 C493 534 549 204 515 60 Q498 -5 438 23",
    "M108 292 C198 354 366 251 589 369"]
  yield "I", 346, ["M206 613 C161 468 218 34 130 26",
                   ("M44 561 Q86 627 321 622",1,.36,.55),"M38 43 Q128 70 284 17"]
  yield "J", 457, [
    "M37 497 C12 630 169 620 421 625",
    "M320 617 C251 503 404 8 171 -15 C25 -30 -2 116 82 148 Q139 170 146 101"]
  yield "K", 607, [cap,"M32 531 C24 597 129 664 218 594",
                   "M135 241 C229 285 462 535 488 627",
                   "M252 347 C391 287 396 -75 588 38"]
  yield "L", 501, ["M55 458 C265 563 257 702 166 635 C86 577 178 210 90 34",
                   "M30 14 C156 119 379 -75 479 126"]
  yield "M", 768, ["M32 15 C153 97 92 416 156 625", "M54 561 C143 753 166 471 340 64",
                   ("M336 59 Q483 387 599 621",.99,.63,.76),
                   "M607 617 C616 522 511 -125 733 52"]
  yield "N", 632, ["M37 65 C186 -125 96 378 132 581", "M45 553 Q89 671 164 544 Q353 209 486 11",
                   "M484 11 C527 251 443 708 593 613"]
  yield "O", 617, [oval]
  yield "P", 538, [cap,"M42 510 C7 694 519 674 456 414 C423 278 214 228 143 284",
                   ("M33 21 Q104 66 234 36",.77)]
  yield "Q", 641, [oval,"M162 115 C338 338 441 -236 630 -49 Q663 -17 647 23"]
  yield "R", 572, [cap, upper,"M225 313 C390 313 352 -96 556 49"]
  yield "S", 532, [
    "M345 443 C528 473 445 680 248 605 C99 548 13 390 258 321 C684 201 425 -43 174 26 C10 71 56 223 164 171",
    ("M398 535 Q352 509 345 443",.78)]
  yield "T", 595, [
    "M45 487 C-2 709 387 556 576 649", "M326 613 C269 439 356 -76 177 32",
    ("M238 347 Q304 370 413 390",.83,.56,.27)]
  yield "U", 611, ["M38 530 C190 758 129 449 116 266 C90 -101 461 -15 499 308",
                   "M532 623 Q476 371 500 18"]
  yield "V", 574, ["M29 541 Q123 720 156 511 Q208 174 264 16",
                   ("M260 17 C438 377 614 709 429 612 Q381 587 402 529",.93,.83,.43)]
  yield "W", 810, ["M31 558 Q133 687 144 479 C173 -36 218 -201 392 430",
                   "M400 483 C454 245 474 -277 670 222 C765 464 774 658 656 615 Q607 597 630 525"]
  yield "X", 588, ["M42 553 C164 709 219 338 424 76 Q476 10 560 29",
                   ("M49 3 C194 110 428 592 536 627",1,.68,.6)]
  yield "Y", 580, ["M22 566 C143 713 164 387 300 271",
                   "M502 528 C561 626 492 724 361 410 C254 153 346 -68 149 26"]
  yield "Z", 574, ["M59 507 C81 699 327 560 507 627", ("M513 621 Q218 261 63 17",1.38,.69,.78),
                   "M61 19 C173 139 448 -63 533 114",("M142 276 Q292 308 414 299",.88)]


def figures():
  yield "0", 508, ["M281 578 C28 571 -27 -3 247 19 C497 39 506 604 255 575", dot(256,282,.8)]
  yield "1", 333, [("M45 421 Q148 474 224 588",1,.25,.87),
                   ("M224 580 Q171 289 175 37",1.09,.74,.82),"M37 26 Q178 59 299 30"]
  yield "2", 485, ["M77 405 C-33 604 436 672 394 430 C373 302 159 128 46 18",
                   "M54 16 C203 116 322 -44 451 90"]
  yield "3", 455, ["M45 483 C98 616 413 630 354 460 C322 368 192 327 118 302",
                   "M121 302 C405 426 505 96 211 24 Q74 -9 42 88"]
  yield "4", 500, ["M279 597 Q185 376 36 164", ("M38 161 Q230 188 475 192",1,.69,.32),
                   ("M361 443 Q324 239 330 -37",1.08,.53,.25)]
  yield "5", 454, ["M117 541 Q264 534 422 589", "M127 534 Q111 421 83 277",
                   "M78 270 C309 446 511 167 293 48 C177 -16 97 9 42 80"]
  yield "6", 480, ["M367 545 C262 676 25 291 100 115 C169 -47 413 5 403 197 C394 358 186 388 87 197"]
  yield "7", 466, ["M43 494 C104 631 283 519 418 586",("M413 578 Q231 274 161 -76",1.07,.48,.45),
                   ("M85 247 Q248 291 381 270",.77)]
  yield "8", 473, ["M240 298 C-24 437 110 622 284 572 C454 523 406 377 237 298 C-2 188 46 -43 286 21 C455 66 422 214 225 306"]
  yield "9", 478, ["M94 23 C226 -100 503 379 343 533 C229 643 24 508 76 336 C125 175 331 232 385 387"]


def punctuation():
  comma = "M42 -96 Q128 -53 110 57"
  yield ".", 190, [dot(94,48,1.12)]
  yield ",", 189, [dot(99,54),comma]
  yield ":", 189, [dot(95,58),dot(101,304)]
  yield ";", 189, [dot(98,58),dot(105,298),comma]
  yield "!", 229, ["M150 633 Q79 278 102 163",dot(93,54,1.18)]
  yield "?", 411, ["M117 426 C-10 486 149 671 296 576 C472 462 85 315 192 170",dot(187,56,1.13)]
  yield "@", 757, ["M452 358 C301 512 138 201 284 140 Q366 106 447 229",
                   "M469 409 C302 -100 848 202 627 500 C462 722 73 541 68 227 C64 -60 391 -124 590 38"]
  yield "#", 540, ["M235 586 L88 -13","M434 594 L289 -8","M72 353 L507 383","M28 165 L467 197"]
  yield "$", 462, ["M380 435 C349 659 -146 408 240 300 C580 205 196 -74 48 112",
                   ("M261 634 L186 -57",.67,.7,.69)]
  yield "%", 620, ["M488 598 L128 -15","M165 556 C42 550 23 308 160 344 C269 373 284 561 155 556",
                   "M470 224 C363 247 313 -4 458 28 C574 54 577 243 446 224"]
  yield "&", 634, ["M558 79 C433 -12 211 277 199 442 C186 620 366 670 380 539 C396 384 -33 250 95 78 C192 -52 406 62 482 237 Q532 352 594 299"]
  yield "*", 385, [("M194 600 L186 307",.79), ("M67 541 L317 374",.84), ("M62 379 L325 533",.84)]
  yield "+", 482, ["M245 441 L228 70","M49 240 Q216 262 433 253"]
  yield "=", 480, ["M47 313 L423 327","M44 162 L423 176"]
  yield "/", 387, ["M342 656 L47 -91"]
  yield chr(92), 387, ["M43 650 L345 -91"]
  yield "|", 220, ["M124 672 L93 -127"]
  yield "(", 276, ["M235 679 C-5 502 38 22 203 -132"]
  yield ")", 276, ["M74 679 C268 504 210 -20 37 -135"]
  yield "<", 433, ["M371 427 L62 204","M64 205 L343 9"]
  yield ">", 433, ["M57 427 L361 206","M360 209 L60 7"]
  yield "[", 314, ["M101 641 L81 -108","M88 640 L284 660","M73 -104 L253 -116"]
  yield "]", 314, ["M233 648 L207 -104","M38 640 L237 650","M33 -112 L220 -103"]
  yield "{", 337, ["M307 652 C31 681 308 292 29 269","M29 268 C262 258 31 -141 271 -110"]
  yield "}", 337, ["M72 654 C308 677 64 299 300 269","M300 269 C31 221 289 -109 34 -118"]
  yield "~", 455, ["M42 221 C173 402 265 111 420 295"]
  yield "^", 375, ["M43 419 L195 608","M191 607 L341 425"]
  yield "_", 491, [("M10 -90 L482 -81",.85,1,1)]
  yield "-", 319, [("M46 199 Q180 211 275 223",.98,.86,.79)]
  yield "–", 536, [("M46 203 Q265 209 490 218",.87,.86,.81)]
  yield "—", 821, [("M41 207 Q371 209 780 216",.85,.97,.98)]
  yield "·", 205, [dot(102,224,.88)]
  yield "…", 535, [dot(x,45) for x in (90,264,440)]
  yield "°", 308, ["M172 626 C36 633 23 421 164 455 C272 481 258 631 154 626"]
  yield "‘", 174, ["M134 650 Q6 531 107 486"]
  yield "“", 319, ["M141 650 Q7 527 103 481","M283 658 Q143 529 249 493"]
  yield "’", 174, ["M56 465 Q173 558 76 627"]
  yield "”", 319, ["M41 466 Q175 563 76 632","M189 467 Q316 578 213 641"]
  yield "'", 170, ["M100 621 L73 467"]
  yield '"', 301, ["M101 629 L71 474","M231 627 L203 468"]
  yield "`", 252, ["M62 646 Q94 561 192 511"]


def joined():
  # Shared crossbars and a single return stroke; disabling liga restores the letters.
  stem = "M172 552 C124 357 61 -131 281 66"
  yield "t_t", 562, [stem,"M401 508 C357 324 306 -124 531 75",
                      ("M24 300 Q181 358 536 346",.94,.78,.38)]
  yield "t_h", 715, [stem,"M333 17 C351 181 282 632 392 685 C484 729 531 556 335 476",
                     "M334 144 C393 360 572 408 579 206 C581 112 547 -68 673 75",
                     ("M25 314 Q170 358 390 338",.87,.78,.44)]
  yield "f_f", 584, ["M27 -107 C182 -172 42 449 166 614 C223 690 319 630 369 555",
                     "M263 -64 C428 -194 302 488 421 665 C490 768 615 672 522 593",
                     "M23 315 Q171 339 539 341"]
  yield "f_l", 509, ["M22 -93 C182 -177 57 371 163 610 C202 700 301 710 352 587",
                     "M305 419 C443 491 519 715 425 699 C340 684 335 511 335 318 C335 156 297 -71 479 77",
                     ("M22 311 Q142 339 327 333",.95,.76,.37)]
  yield "f_i", 506, ["M18 -98 C159 -137 61 430 158 609 C221 725 376 707 392 533",
                     "M22 302 Q204 326 394 342","M387 336 C369 205 286 -99 486 84",dot(388,503)]


def initials():
  yield "J", 537, [
    "M173 490 C19 400 -45 618 157 637 C282 649 431 566 509 659",
    "M404 606 C351 504 513 90 271 -16 C114 -85 12 41 88 129 C138 188 243 125 177 78",
    ("M174 493 Q76 552 137 593",.58),
    ("M446 530 Q307 474 311 393",.72)]
  yield "S", 570, [
    "M331 423 C564 480 439 716 223 590 C-76 415 299 343 407 257 C635 76 282 -90 114 49 C10 135 123 243 205 167 Q228 144 211 101",
    ("M329 426 Q316 508 417 542",.72),
    ("M86 257 C134 323 454 232 520 360",.54)]
  yield "g", 478, [
    "M348 285 C264 411 49 307 61 138 C69 19 204 -32 327 129",
    "M352 354 C315 147 414 -212 156 -208 C-15 -205 -5 -43 137 -75 C252 -100 369 -207 530 -115 Q591 -80 562 -43",
    ("M541 -106 C490 -71 493 -13 559 -41",.69)]


def write_latin(emit):
  glyphs={".notdef":(420,drawing(["M65 43 L214 509", "M213 509 L365 40", "M365 40 L65 43"])),
          "space":(219,RecordingPen())}
  cmap={32:"space",160:"space"}
  for table in [letters, figures, punctuation]:
    for ch,width,strokes in table():
      name = agl.UV2AGL.get(ord(ch),f"uni{ord(ch):04X}")
      assert ord(ch) not in cmap and name not in glyphs
      glyphs[name]=(width,drawing(strokes))
      cmap[ord(ch)]=name
  assert set(range(32,127)) <= set(cmap)
  subs=[]
  for name,width,strokes in joined():
    glyphs[name]=(width,drawing(strokes))
    subs.append("sub "+name.replace("_"," ")+" by "+name+";")
  titles=[]
  for name,width,strokes in initials():
    glyphs[name+".ss01"]=(width,drawing(strokes))
    titles.append(f"sub {name} by {name}.ss01;")
  pairs = [
    ("A","V W Y", -53), ("A","T", -45), ("A","v w y", -19),
    ("V W Y","a c e g o p q r s u y", -49), ("T","a c e g m n o p q r s u v w y", -49),
    ("F","a c e g o q s", -33), ("P","a e o", -28), ("L","T V W Y", -48),
    ("K R","a c e o u", -27), ("B D O","A", -18), ("C","r o e", -24),
    ("J J.ss01","i u", -18), ("T","h", -25), ("W V Y","A", -40),
    ("o c e","v w x y", -14), ("v w x y","a o e", -18), ("r","o e a", -20),
    ("l","i", -8), ("g","j", 31), ("t","e o a", -17),
    ("f","b d k h", 12), ("r","period comma", -38), ("w y v","period comma", -32),
  ]
  kern = [f"pos [{left}] [{right}] {amount};" for left,right,amount in pairs]
  features = "feature liga { "+" ".join(subs)+" } liga;\nfeature kern { "+" ".join(kern)+" } kern;"
  features += "\nfeature ss01 { "+" ".join(titles)+" } ss01;"
  emit("Blackflow Folia","blackflow-folia",1000,760,-240,glyphs,cmap,features,625,341)
