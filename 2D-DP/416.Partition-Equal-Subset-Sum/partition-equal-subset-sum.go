func canPartition(nums []int) bool {
    total := 0
    for i := 0; i < len(nums); i++ {
        total += nums[i]
    }
    
    
    if total % 2 != 0 {
        return false
    }
    
    half := total / 2
    
    bits := big.NewInt(1)
    
    for _, num := range nums {
        original := new(big.Int).Set(bits)
        shifted := new(big.Int).Lsh(original, uint(num))
        bits.Or(original, shifted)
        
        if bits.Bit(half) == 1 {
            return true
        }
    }
    if bits.Bit(half) == 1 {
        return true
    } else {
        return false
    }
}
