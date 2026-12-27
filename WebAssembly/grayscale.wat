(module
 (memory (export "memory") 1)
 (func (export "grayscale") (param $length i32)
  (local $i i32) (local $g i32)
  (block $done
   (loop $pixels
    (br_if $done (i32.ge_u (local.get $i) (local.get $length)))
    (local.set $g
     (i32.shr_u
      (i32.add
       (i32.add
        (i32.mul (i32.load8_u (local.get $i)) (i32.const 77))
        (i32.mul (i32.load8_u offset=1 (local.get $i)) (i32.const 150)))
       (i32.mul (i32.load8_u offset=2 (local.get $i)) (i32.const 29)))
      (i32.const 8)))
    (i32.store8 (local.get $i) (local.get $g))
    (i32.store8 offset=1 (local.get $i) (local.get $g))
    (i32.store8 offset=2 (local.get $i) (local.get $g))
    (local.set $i (i32.add (local.get $i) (i32.const 4)))
    (br $pixels)))))
